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


# This project uses a fixed, dependency-free subset of YAML. Fail closed on
# other layouts instead of accepting malformed or duplicated metadata.
HEADER = re.compile(
    r'name: kantu-chaizhao\n'
    r'description: (?P<description>[^\n]+)\n'
    r'slug: kantu-chaizhao\n'
    r'displayName: (?P<title>[^\n]+)\n'
    r'version: "(?P<version>\d+\.\d+\.\d+)"\n'
    r'summary: (?P<summary>[^\n]+)\n'
    r'license: LicenseRef-Kantu-Chaizhao-3\.0\n'
    r'metadata:\n'
    r'  displayName: (?P=title)\n'
    r'  version: "(?P=version)"\n'
    r'  author: amethyst-cosmos\n'
    r'  repository: https://github\.com/amethyst-cosmos/kantu-chaizhao\n'
)
STYLE = {
    "overall": "medium rendering",
    "palette": "tone base primary accent limits",
    "light": "direction shadows highlights grain",
    "composition": "aspect layout view depth space",
    "materials": "surface edges scale linework pattern",
    "typography": "primary secondary hierarchy alignment",
    "reuse": "keep avoid seed",
}


def unique_object(pairs):
    obj = dict(pairs)
    check(len(pairs) == len(obj), "Duplicate style field")
    return obj


def validate_style(style):
    check(isinstance(style, dict) and style.keys() == STYLE.keys(), "Inconsistent style fields")
    for section, fields in STYLE.items():
        block = style[section]
        check(isinstance(block, dict) and set(block) == set(fields.split()),
              f"Invalid keys in {section}")
        for key, value in block.items():
            if key in ("keep", "avoid"):
                valid = isinstance(value, list) and all(isinstance(x, str) for x in value)
            else:
                valid = value is None or isinstance(value, str)
            check(valid, f"Invalid type for {section}.{key}")


def validate():
    check(not SKILL.is_symlink() and SKILL.is_file(), "Missing regular SKILL.md")
    data = SKILL.read_bytes()
    text = data.decode("utf-8")
    parts = text.split("---\n", 2)
    check(len(parts) == 3 and parts[0] == "", "Missing front matter")
    head, body = parts[1:]
    meta = HEADER.fullmatch(head)
    check(meta, "Unexpected skill metadata or indentation")
    for field in ("description", "title", "summary"):
        value = meta[field]
        check(re.fullmatch(r'[\u4e00-\u9fff][^\x00-\x1f]*', value)
              and not re.search(r':(?:\s|$)|\s#', value) and len(value) <= 1024,
              f"Invalid YAML plain text for {field}")
    version = meta["version"]
    check(body.startswith("\n# " + meta["title"] + "\n") and "ImageGen" in body,
          "Missing instructions or inconsistent title")
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    terms, separator, scope = license_text.partition("\n## 仓库内的许可边界")
    legacy = (ROOT / "LICENSES" / "MIT.txt").read_text(encoding="utf-8").strip()
    check(separator and "LICENSES/MIT.txt" in scope and "书面授权" in terms,
          "Missing license scope")
    check(terms.strip() in body and body.rstrip().endswith(legacy) and legacy.startswith("MIT License"),
          "Package must include the complete 3.0 terms and the original MIT notice")
    credit = "本次拆解使用了「看图拆招 3.0」，由紫宝星球提供。"
    for document in (body, (ROOT / "SkillHub.md").read_text(encoding="utf-8"),
                     (ROOT / "README.md").read_text(encoding="utf-8")):
        check(credit in document and "付费集成" in document and "书面授权" in document,
              "Missing credit or commercial use disclosure")
    examples = re.findall(r"```json\n(.*?)\n```", body, re.S)
    check(len(examples) == 1, "Expected exactly one style JSON")
    validate_style(json.loads(examples[0], object_pairs_hook=unique_object))
    for file in (SKILL, ROOT / "README.md", ROOT / "SkillHub.md", ROOT / "CHANGELOG.md",
                 ROOT / "assets" / "radio-prompt.txt"):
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
