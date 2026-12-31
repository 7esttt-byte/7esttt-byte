"""
Stats Generator — GitHub stats cards
"""

from typing import Dict, Optional


class StatsGenerator:
    """Generate GitHub stats cards"""

    THEMES = [
        "default", "dark", "radical", "merko", "gruvbox",
        "tokyonight", "onedark", "cobalt", "synthwave",
        "highcontrast", "dracula"
    ]

    def __init__(self, username: str):
        self.username = username
        self.stats: Dict[str, str] = {}

    def github_stats(
        self,
        theme: str = "default",
        show_icons: bool = True,
        hide_border: bool = False,
        count_private: bool = True,
        include_all_commits: bool = True
    ) -> str:
        """
        Generate GitHub stats card

        Args:
            theme: Color theme
            show_icons: Show icons
            hide_border: Hide card border
            count_private: Count private contributions
            include_all_commits: Include all-time commits

        Returns:
            Markdown image string
        """
        url = f"https://github-readme-stats.vercel.app/api?username={self.username}"

        params = [
            f"theme={theme}",
            f"show_icons={str(show_icons).lower()}",
            f"hide_border={str(hide_border).lower()}",
            f"count_private={str(count_private).lower()}",
            f"include_all_commits={str(include_all_commits).lower()}"
        ]

        url += "?" + "&".join(params)

        markdown = f"![GitHub Stats]({url})"
        self.stats['github'] = markdown

        return markdown

    def top_languages(
        self,
        theme: str = "default",
        layout: str = "compact",
        hide_border: bool = False,
        langs_count: int = 10
    ) -> str:
        """
        Generate top languages card

        Args:
            theme: Color theme
            layout: Card layout (compact, normal, donut)
            hide_border: Hide card border
            langs_count: Number of languages to show

        Returns:
            Markdown image string
        """
        url = f"https://github-readme-stats.vercel.app/api/top-langs/?username={self.username}"

        params = [
            f"theme={theme}",
            f"layout={layout}",
            f"hide_border={str(hide_border).lower()}",
            f"langs_count={langs_count}"
        ]

        url += "?" + "&".join(params)

        markdown = f"![Top Languages]({url})"
        self.stats['languages'] = markdown

        return markdown

    def streak_stats(
        self,
        theme: str = "default",
        hide_border: bool = False
    ) -> str:
        """
        Generate streak stats card

        Args:
            theme: Color theme
            hide_border: Hide card border

        Returns:
            Markdown image string
        """
        url = f"https://github-readme-streak-stats.herokuapp.com/?user={self.username}"

        params = [
            f"theme={theme}",
            f"hide_border={str(hide_border).lower()}"
        ]

        url += "&" + "&".join(params)

        markdown = f"![GitHub Streak]({url})"
        self.stats['streak'] = markdown

        return markdown

    def trophy_stats(
        self,
        theme: str = "default",
        no_frame: bool = False,
        column: int = 7
    ) -> str:
        """
        Generate trophy stats

        Args:
            theme: Color theme
            no_frame: Hide frame
            column: Number of columns

        Returns:
            Markdown image string
        """
        url = f"https://github-profile-trophy.vercel.app/?username={self.username}"

        params = [
            f"theme={theme}",
            f"no-frame={str(no_frame).lower()}",
            f"column={column}"
        ]

        url += "&" + "&".join(params)

        markdown = f"![Trophy]({url})"
        self.stats['trophy'] = markdown

        return markdown

    def activity_graph(
        self,
        theme: str = "default"
    ) -> str:
        """
        Generate activity graph

        Args:
            theme: Color theme

        Returns:
            Markdown image string
        """
        url = f"https://activity-graph.herokuapp.com/graph?username={self.username}"

        params = [f"theme={theme}"]
        url += "&" + "&".join(params)

        markdown = f"![Activity Graph]({url})"
        self.stats['activity'] = markdown

        return markdown

    def get_all_stats(self) -> Dict[str, str]:
        """Get all generated stats"""
        return self.stats

    def generate_full_stats_section(self, theme: str = "default") -> str:
        """
        Generate complete stats section

        Args:
            theme: Color theme for all cards

        Returns:
            Markdown string with all stats
        """
        sections = []

        sections.append("## 📊 GitHub Stats\n")
        sections.append(self.github_stats(theme=theme))
        sections.append("")
        sections.append(self.streak_stats(theme=theme))
        sections.append("")
        sections.append(self.top_languages(theme=theme))
        sections.append("")

        return "\n".join(sections)
