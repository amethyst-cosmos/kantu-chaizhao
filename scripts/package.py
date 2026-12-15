"""Build the single-file SkillHub package or compare a release with SkillHub."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.request import Request, urlopen
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SLUG = "kantu-chaizhao"
OWNER = "user_6ca367ee"
SKILL = ROOT / "skills" / SLUG / "SKILL.md"
API = "https://api.skillhub.cn/api/v1/skills/" + SLUG


def check(condition, error):
    if not condition:
        raise ValueError(error)


def validate():
    check(not SKILL.is_symlink() and SKILL.is_file(), "Missing regular SKILL.md")
    data = SKILL.read_bytes()
    text = data.decode("utf-8")
    parts = text.split("---\n", 2)
    check(len(parts) == 3 and parts[0] == "", "Missing front matter")
    head, body = parts[1:]
    check(head.splitlines().count("name: " + SLUG) == 1, "Incorrect skill name")
    check(re.search(r"(?m)^description: \S.+$", head), "Missing description")
    check("metadata:\n" in head, "Missing metadata")
    versions = re.findall(r'(?m)^  version: "(\d+\.\d+\.\d+)"$', head)
    check(len(versions) == 1, "Expected exactly one metadata version")
    version = versions[0]
    check("# 看图拆招" in body and "ImageGen" in body, "Missing skill instructions")
    fenced = re.search(r"```json\n(.*?)\n```", body, re.S)
    check(fenced, "Missing style JSON")
    style = json.loads(fenced[1])
    check(set(style) == {"overall", "palette", "light", "composition", "materials",
                         "typography", "reuse"}, "Inconsistent style fields")
    for file in (SKILL, ROOT / "README.md", ROOT / "SkillHub.md", ROOT / "CHANGELOG.md"):
        content = file.read_text(encoding="utf-8")
        check(not re.search(r"file://|/Users/|/home/|[A-Z]:\\Users\\|gh[pousr]_[a-zA-Z0-9]{30,}", content),
              f"Check for private paths or credentials in {file.name}")
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if not link.startswith(("https://", "#")):
                check((file.parent / link).is_file(), f"Broken link in {file.name}: {link}")
    history = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    check(history.split("## ", 1)[1].splitlines()[0] == version, "Update CHANGELOG.md")
    return version, data


def build(version, data):
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    path = out / f"{SLUG}-{version}.zip"
    item = ZipInfo(f"{SLUG}/SKILL.md", date_time=(2026, 1, 1, 0, 0, 0))
    item.create_system = 3
    item.external_attr = 0o100644 << 16
    with ZipFile(path, "w") as package:
        package.writestr(item, data)
    with ZipFile(path) as package:
        check(package.namelist() == [item.filename] and package.read(item) == data, "Bad package")
    digest = sha256(path.read_bytes()).hexdigest()
    (out / "SHA256SUMS").write_text(f"{digest}  {path.name}\n", encoding="ascii")
    print(f"Package {path.name}  {digest}")


def fetch(suffix):
    req = Request(API + suffix, headers={"User-Agent": "amethyst-cosmos/kantu-chaizhao"})
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def verify(version, data):
    info = fetch("")
    check(info["owner"]["handle"] == OWNER and info["skill"]["slug"] == SLUG,
          "Unexpected SkillHub owner or slug")
    live = info["latestVersion"]["version"]
    print(f"GitHub v{version} / SkillHub @{OWNER}/{SLUG} v{live}")
    check(version == live, "Versions differ. Check the approval and release status.")
    overview = info["skill"].get("overviewMd") or ""
    expected_text = (ROOT / "SkillHub.md").read_text(encoding="utf-8")
    check(overview.strip().replace("\r\n", "\n") == expected_text.strip(),
          "Published overview differs from SkillHub.md")
    files = fetch("/files?version=" + version)
    check(files["version"] == version, "Unexpected response version")
    expected = {"SKILL.md": sha256(data).hexdigest()}
    check(len(files["files"]) == 1 and
          {x["path"]: x["sha256"] for x in files["files"]} == expected,
          "Published SKILL.md differs or unexpected files are present")
    print("SKILL.md SHA-256 matches:", expected["SKILL.md"])
    reports = info.get("securityReports") or {}
    for lab in ("keen", "sanbu"):
        status = (reports.get(lab) or {}).get("status")
        print(lab, status)
        check(status == "benign", f"Check {lab} report on SkillHub")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", help="Require the tag to match the skill version")
    parser.add_argument("--verify", action="store_true", help="Check live SkillHub files")
    args = parser.parse_args()
    version, data = validate()
    print(f"Skill {SLUG} v{version}")
    if args.tag is not None:
        check(args.tag == "v" + version, "Tag and metadata version differ")
    if args.verify:
        verify(version, data)
    else:
        build(version, data)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError) as error:
        sys.exit(f"Check failed: {error}")
