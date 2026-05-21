"""
Intake Agent - Processes user input and maps interests to focus areas.
Supports 8 career paths with curated skill mappings.
"""


class IntakeAgent:
    # Expanded career paths with detailed focus areas
    FOCUS_MAP = {
        "AI": ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "NLP"],
        "Web Development": ["HTML/CSS", "JavaScript", "React", "Node.js", "TypeScript", "Next.js"],
        "Data Science": ["Python", "Pandas", "NumPy", "SQL", "Visualization", "Statistics"],
        "Cybersecurity": ["Networking", "Linux", "Python", "Ethical Hacking", "SIEM", "Cryptography"],
        "Cloud Computing": ["AWS", "Azure", "Docker", "Kubernetes", "Terraform", "CI/CD"],
        "Mobile Development": ["React Native", "Flutter", "Dart", "Swift", "Kotlin", "Firebase"],
        "Blockchain": ["Solidity", "Ethereum", "Smart Contracts", "Web3.js", "DeFi", "Rust"],
        "Game Development": ["Unity", "C#", "Unreal Engine", "C++", "3D Math", "Game Design"],
    }

    def process(self, user_input: dict) -> dict:
        interest = user_input.get("interest", "AI")
        level = user_input.get("level", "beginner")
        goal = user_input.get("goal", "Get a Job")

        focus_areas = self.FOCUS_MAP.get(interest, ["Python", "Programming Basics", "Problem Solving"])

        return {
            "interest": interest,
            "level": level,
            "goal": goal,
            "focus_areas": focus_areas
        }
