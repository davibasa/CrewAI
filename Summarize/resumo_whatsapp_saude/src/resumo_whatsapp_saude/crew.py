# src/resumo_whatsapp_saude/crew.py

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import MySQLSearchTool
import os

# Configurações do banco de dados
os.environ["MYSQL_HOST"] = "seu_host"
os.environ["MYSQL_USER"] = "seu_usuario"
os.environ["MYSQL_PASSWORD"] = "sua_senha"
os.environ["MYSQL_DATABASE"] = "seu_banco_de_dados"

# Definição da ferramenta MySQL
mysql_tool = MySQLSearchTool(
    query="SELECT conteudo FROM messages",
    host=os.environ["MYSQL_HOST"],
    user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    database=os.environ["MYSQL_DATABASE"]
)


@CrewBase
class ResumoWhatsAppSaudeCrew:
    @agent
    def resumidor(self) -> Agent:
        return Agent(
            config=self.agents_config['resumidor'],
            tools=[DBConnectorTool()],
            verbose=True
        )

    @agent
    def analista(self) -> Agent:
        return Agent(
            config=self.agents_config['analista'],
            verbose=True
        )

    @task
    def tarefa_resumo(self) -> Task:
        return Task(
            config=self.tasks_config['tarefa_resumo'],
        )

    @task
    def tarefa_insights(self) -> Task:
        return Task(
            config=self.tasks_config['tarefa_insights'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
