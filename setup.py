from setuptools import setup, find_packages

setup(
    name="incident_ai_agent",
    version="0.1.0",
    description="Agent AI para analizar tiquetes de incidentes",
    packages=find_packages(where="."),
    include_package_data=True,
    install_requires=[
        # dejar vacío aquí: se instalará requirements.txt en Dockerfile
    ],
)