from cx_Freeze import setup, Executable

build_exe_options = {
    "packages": [
        "fastapi", "hypercorn", "asyncio", "node2vec", "networkx", "pydantic", "threading", "time"
    ],
    "includes": []
}

setup(
    name="SciWorkNode2vec",
    version="1.0",
    description="FastAPI в .exe",
    executables=[Executable("main3.py")]
)