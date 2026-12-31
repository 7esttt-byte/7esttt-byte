"""
Animations — Add animations to profile
"""


class AnimationGenerator:
    """Generate animations for GitHub profile"""

    def add_typing_effect(self, text: str, speed: int = 50) -> str:
        """Add typing effect"""
        lines = text.replace(' ', '+')
        return f'<img src="https://readme-typing-svg.herokuapp.com/?lines={lines}&center=true&width=500&height=50">'

    def add_wave(self, emoji: str = "👋", size: int = 30) -> str:
        """Add waving emoji"""
        return f'<img src="https://raw.githubusercontent.com/MartinHeinz/MartinHeinz/master/wave.gif" width="{size}px">'

    def add_snake(self, username: str) -> str:
        """Add snake eating contributions animation"""
        return f'<img src="https://raw.githubusercontent.com/{username}/{username}/output/github-contribution-grid-snake.svg">'

    def add_banner(self, text: str, color: str = "blue") -> str:
        """Add animated banner"""
        banner_text = text.replace(' ', '+')
        return f'<img src="https://capsule-render.vercel.app/api?type=waving&color={color}&height=200&section=header&text={banner_text}&fontSize=50">'

    def add_counter(self) -> str:
        """Add visitor counter"""
        return '<img src="https://visitor-badge.laobi.icu/badge?page_id=github-profile-generator">'
