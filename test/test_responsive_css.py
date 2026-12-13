import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ResponsiveDesignTokensTests(unittest.TestCase):
    def test_style_css_contains_tokens_breakpoints_and_theme(self):
        css = (ROOT / "style.css").read_text(encoding="utf-8")
        # Root tokens
        for token in [":root", "--color-brand-primary:", "--font-size-base:", "--space-4:", "--radius-md:", "--shadow-soft:"]:
            self.assertIn(token, css)
        # All 4 required breakpoints
        for bp in ["320px", "768px", "1024px", "1440px"]:
            self.assertIn(bp, css)
        # Glassmorphism, dark mode, and overflow protection
        self.assertIn("backdrop-filter:", css)
        self.assertIn('[data-theme="dark"]', css)
        self.assertIn("overflow-x: hidden;", css)

    def test_index_html_links_style_css_and_has_viewport_meta(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('name="viewport"', html)
        self.assertIn('href="style.css"', html)
        self.assertIn('id="theme-toggle"', html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
