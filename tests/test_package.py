import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import package


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "SKILL.md"
        self.original = package.SKILL.read_text(encoding="utf-8")
        override = patch.object(package, "SKILL", self.file)
        override.start()
        self.addCleanup(override.stop)

    def test_good_example(self):
        self.file.write_text(self.original, encoding="utf-8")
        self.assertEqual(package.validate()[1], self.file.read_bytes())

    def test_invalid_inputs(self):
        for old, bad in [
            ('"view": null,', ''),
            ('"light": {', '"lights": {'),
            ('"seed": null', '"seed": 52'),
            ('"avoid": []', '"avoid": "none"'),
            ('"keep": []', '"keep": [false]'),
            ('"view": null,', '"view": null, "view": null,'),
            ('slug: kantu-chaizhao', 'slug: duplicate-skill'),
            ('license: LicenseRef-Kantu-Chaizhao-3.0', 'license: MIT'),
            ('本次拆解使用了', '改动署名'),
            ('免费、非独占', '有偿、非独占'),
            ('MIT License', 'missing notice'),
            ('description: ', 'description: bad: '),
            ('description: ', 'description: 图像: 误写描述 '),
            ('metadata:', 'metadata:\n  version: "0.0.1"'),
            ('  version: "', '  version: "99.'),
            ('  displayName: ', '  displayName: 名称不一致'),
            ('  author:', ' author:'),
        ]:
            with self.subTest(bad=bad, old=old):
                self.assertIn(old, self.original)
                self.file.write_text(self.original.replace(old, bad, 1), encoding="utf-8")
                with self.assertRaises(ValueError):
                    package.validate()
