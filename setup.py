from setuptools import setup, find_packages

setup(
    name="lumora",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "speechrecognition",
        "pyttsx3",
        "pandas",
        "pyaudio"
    ],
    entry_points={
        "console_scripts": [
            "lumora=lumora.main:run_lumora",
        ],
    },
)
