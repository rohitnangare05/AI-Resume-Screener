# skill -> (typical days to learn basics, what to learn / build)
LEARNING = {
    "docker": (5, "Learn images, containers, Dockerfile and docker-compose. Containerize your Library Management System."),
    "rest api": (4, "Learn HTTP methods, status codes and REST design. Build CRUD endpoints with Express and test them in Postman."),
    "typescript": (7, "Learn types, interfaces and generics. Convert one of your small JavaScript projects to TypeScript."),
    "aws": (10, "Learn EC2, S3 and IAM basics. Deploy a small Node app on EC2 or a free-tier service."),
    "agile": (2, "Learn Scrum roles, sprints and user stories. Plan one of your projects on a Kanban board."),
    "kubernetes": (10, "Learn pods, deployments and services after you are comfortable with Docker."),
    "postgresql": (5, "Learn SQL joins, indexes and transactions in PostgreSQL. Rebuild one project's database in it."),
    "python": (14, "Learn syntax, functions, and file handling, then build a small script or API."),
    "fastapi": (4, "Learn routes, request models and automatic docs. Build a small CRUD API."),
    "django": (10, "Learn models, views and templates. Build a blog or a simple CRUD app."),
    "machine learning": (30, "Learn supervised learning with scikit-learn and complete one small prediction project."),
    "tensorflow": (14, "Learn tensors and Keras models. Train a simple image or text classifier."),
    "pandas": (5, "Learn DataFrames, filtering and groupby. Clean and summarize a CSV dataset."),
    "linux": (5, "Learn the shell, file permissions and basic commands. Practice on WSL or a VM."),
    "github": (1, "Push each project to GitHub with a clear README."),
}

DEFAULT = (7, "Study the official documentation and build one small project using it.")


def roadmap(missing_required, missing_nice):
    """Return a list of dicts, required skills first."""
    items = []
    for priority, skills in (("High (required)", missing_required), ("Medium (nice to have)", missing_nice)):
        for s in skills:
            days, plan = LEARNING.get(s, DEFAULT)
            items.append({"skill": s, "priority": priority, "days": days, "plan": plan})
    return items