🌬️ Wind Data ETL Pipeline

Pipeline de dados completo para ingestão, transformação e armazenamento de dados de vento e potência, utilizando arquitetura moderna baseada em containers e orquestração com Dagster.

📌 Visão Geral

Este projeto implementa um pipeline de ETL (Extract, Transform, Load) que:

Extrai dados de vento e potência de uma API
Realiza transformações agregadas em janelas de tempo
Armazena os dados processados em um banco relacional
Orquestra todo o fluxo utilizando Dagster
🏗️ Arquitetura

O sistema é composto pelos seguintes serviços:

Source DB (PostgreSQL)
Banco de origem com dados simulados (1 minuto de frequência)
API (FastAPI)
Camada de acesso aos dados do Source DB
ETL Service
Responsável por extrair, transformar e carregar os dados
Target DB (PostgreSQL)
Banco de destino com dados agregados
Dagster
Orquestrador do pipeline com execução particionada por data
pgAdmin (opcional)
Interface visual para gerenciamento dos bancos
🔄 Fluxo do Pipeline
Source DB → API → ETL → Target DB
                     ↓
                  Dagster
Etapas:
Extract: Consome dados da API por intervalo de data
Transform: Agrupa em janelas (6 ou 10 minutos) e calcula:
Média
Mínimo
Máximo
Desvio padrão
Load: Persiste os dados no Target DB
🧱 Modelagem do Target DB
Tabela: signal
Campo	Tipo	Descrição
id	int	Identificador
name	string	Nome da métrica

Exemplo:

wind_speed_mean
power_max
Tabela: data
Campo	Tipo	Descrição
id	int	Identificador
timestamp	datetime	Timestamp agregado
signal_id	int	FK para signal
value	float	Valor da métrica
⚙️ Tecnologias Utilizadas
Python 3.11
FastAPI
PostgreSQL
SQLAlchemy
Pandas
Dagster
Docker / Docker Compose
🐳 Como Executar o Projeto
Pré-requisitos
Docker
Docker Compose
1. Clonar o repositório
git clone <repo-url>
cd projeto
2. Subir os containers
docker compose up --build
3. Acessar os serviços
API: http://localhost:8000
Dagster UI: http://localhost:3000
pgAdmin: http://localhost:5050
4. Executar o pipeline
Acesse o Dagster UI
Vá em Assets
Materialize os assets:
raw_data
transformed_data
loaded_data
📅 Particionamento

O pipeline é particionado por data:

Cada execução processa um dia específico
Permite reprocessamento e escalabilidade
🧠 Decisões Técnicas
1. Uso de múltiplos Dockerfiles

Optamos por separar os serviços em diferentes Dockerfiles:

Dockerfile.api
Dockerfile.etl
Dockerfile.dagster
✅ Vantagens:
Isolamento de dependências
Build mais rápido e independente
Melhor organização e manutenção
Possibilidade de escalar serviços separadamente
2. Uso de API entre Source DB e ETL

Em vez de conectar diretamente ao banco:

✅ Motivos:
Desacoplamento da fonte de dados
Simulação de ambiente real (microserviços)
Segurança e controle de acesso
Facilidade para trocar a fonte futuramente
3. Modelagem normalizada no Target DB

Separação entre signal e data:

✅ Benefícios:
Evita duplicação de nomes de métricas
Flexibilidade para adicionar novos indicadores
Melhor performance em consultas analíticas
4. Orquestração com Dagster

Escolhido ao invés de Airflow:

✅ Motivos:
Abordagem baseada em assets
Melhor rastreabilidade de dados
Integração nativa com particionamento
Observabilidade mais rica
5. Uso de Docker Compose
✅ Benefícios:
Ambiente reproduzível
Fácil setup local
Orquestração de múltiplos serviços
6. Separação de responsabilidades (ETL)

O ETL foi dividido em:

extract.py
transform.py
load.py
✅ Benefícios:
Código mais limpo e testável
Reutilização de componentes
Facilidade de manutenção
7. Dados simulados no Source DB
✅ Motivo:
Permitir testes independentes de fontes externas
Garantir previsibilidade nos dados
📊 Possíveis Evoluções
Integração com ferramentas de BI (ex: Power BI, Metabase)
Deploy em ambiente cloud (AWS/GCP)
Monitoramento com Prometheus/Grafana
Data Lake (S3 + Parquet)
Streaming com Kafka

👨‍💻 Autor
Marcos Vinicius Madeira

Linkedin: https://www.linkedin.com/in/marcos-vinicius-madeira-silva/
Github: https://github.com/marcosmadeira34

📄 Licença

Este projeto é livre para uso educacional e avaliação técnica.
