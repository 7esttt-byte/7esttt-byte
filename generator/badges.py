"""
Badge Generator — Create custom badges with shields.io
"""

from typing import Dict, List, Optional
from urllib.parse import quote


class BadgeGenerator:
    """Generate shields.io badges"""

    # Pre-defined badge styles
    STYLES = [
        "plastic", "flat", "flat-square", 
        "for-the-badge", "social"
    ]

    # Pre-defined colors
    COLORS = [
        "brightgreen", "green", "yellowgreen", "yellow",
        "orange", "red", "blue", "lightgrey",
        "success", "important", "critical", "informational"
    ]

    # Pre-defined logos (most popular)
    LOGOS = [
        "python", "javascript", "react", "vue", "angular",
        "nodejs", "django", "flask", "fastapi", "docker",
        "kubernetes", "aws", "gcp", "azure", "linux",
        "git", "github", "gitlab", "vscode", "vim"
    ]

    def __init__(self):
        self.badges: List[str] = []

    def create(
        self,
        label: str,
        message: str,
        color: str = "blue",
        logo: Optional[str] = None,
        logo_color: Optional[str] = None,
        style: str = "for-the-badge",
        link: Optional[str] = None
    ) -> str:
        """
        Create a badge

        Args:
            label: Badge label (left side)
            message: Badge message (right side)
            color: Badge color
            logo: Logo name (from simple-icons)
            logo_color: Logo color
            style: Badge style
            link: Optional link URL

        Returns:
            Markdown badge string
        """
        # Build shields.io URL
        base_url = "https://img.shields.io/badge"

        # URL encode label and message
        label_enc = quote(label.replace("-", "--"))
        message_enc = quote(message.replace("-", "--"))

        # Build URL
        url = f"{base_url}/{label_enc}-{message_enc}-{color}"

        # Add parameters
        params = [f"style={style}"]

        if logo:
            params.append(f"logo={logo}")

        if logo_color:
            params.append(f"logoColor={logo_color}")

        url += "?" + "&".join(params)

        # Build markdown
        alt_text = f"{label} {message}"

        if link:
            badge = f"[![{alt_text}]({url})]({link})"
        else:
            badge = f"![{alt_text}]({url})"

        self.badges.append(badge)
        return badge

    def create_tech_stack(self, technologies: List[Dict]) -> str:
        """
        Create a tech stack section

        Args:
            technologies: List of dicts with keys:
                - name: Tech name
                - version: Version (optional)
                - color: Badge color
                - logo: Logo name

        Returns:
            Markdown string with all badges
        """
        badges = []

        for tech in technologies:
            badge = self.create(
                label=tech['name'],
                message=tech.get('version', ''),
                color=tech.get('color', 'blue'),
                logo=tech.get('logo', tech['name'].lower()),
                style=tech.get('style', 'for-the-badge')
            )
            badges.append(badge)

        return "\n".join(badges)

    def create_social_links(self, links: Dict[str, str]) -> str:
        """
        Create social media links

        Args:
            links: Dict with platform names and URLs
                  e.g., {"twitter": "https://twitter.com/...", "linkedin": "..."}

        Returns:
            Markdown string with social badges
        """
        social_configs = {
            'twitter': {'label': 'Twitter', 'color': '1DA1F2', 'logo': 'twitter'},
            'linkedin': {'label': 'LinkedIn', 'color': '0077B5', 'logo': 'linkedin'},
            'github': {'label': 'GitHub', 'color': '100000', 'logo': 'github'},
            'instagram': {'label': 'Instagram', 'color': 'E4405F', 'logo': 'instagram'},
            'youtube': {'label': 'YouTube', 'color': 'FF0000', 'logo': 'youtube'},
            'facebook': {'label': 'Facebook', 'color': '1877F2', 'logo': 'facebook'},
            'medium': {'label': 'Medium', 'color': '12100E', 'logo': 'medium'},
            'dev.to': {'label': 'Dev.to', 'color': '0A0A0A', 'logo': 'dev.to'},
            'stackoverflow': {'label': 'Stack Overflow', 'color': 'FE7A16', 'logo': 'stackoverflow'},
            'email': {'label': 'Email', 'color': 'D14836', 'logo': 'gmail'}
        }

        badges = []

        for platform, url in links.items():
            config = social_configs.get(platform.lower())
            if config:
                badge = self.create(
                    label=config['label'],
                    message="",
                    color=config['color'],
                    logo=config['logo'],
                    style="for-the-badge",
                    link=url
                )
                badges.append(badge)

        return " ".join(badges)

    def get_all_badges(self) -> List[str]:
        """Get all generated badges"""
        return self.badges

    def clear(self):
        """Clear all badges"""
        self.badges = []
