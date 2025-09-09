# Projeto Kafka - Producer/Consumer de Dados de Temperatura

Este projeto simula um sistema de streaming de dados usando Apache Kafka com Docker Compose, onde um producer gera dados simulados de sensores de temperatura e um consumer processa essas informações.

## Arquitetura

- **Zookeeper**: Coordenação do cluster Kafka
- **Kafka**: Broker de mensagens para streaming de dados
- **Kafka UI**: Interface web para monitoramento do Kafka
- **Producer**: Aplicação Python que gera dados de temperatura simulados
- **Consumer**: Aplicação Python que consome e processa os dados

## Pré-requisitos

- Docker
- Docker Compose
- Git

## Estrutura do Projeto

```
kafka-temperature-project/
├── docker-compose.yml
├── producer.py
├── consumer.py
├── Dockerfile.producer
├── Dockerfile.consumer
└── README.md
```

## Configuração e Execução

### 1. Clone o repositório

```bash
git clone https://github.com/Rafasansouza/deploy-kafka-simulation.git
cd deploy-kafka-simulation
```

### 2. Executar o projeto

#### Iniciar todos os serviços
```bash
docker compose up --build -d
```

#### Verificar status dos containers
```bash
docker compose ps
```

#### Acompanhar logs em tempo real
```bash
# Todos os serviços
docker compose logs -f

# Apenas o producer
docker compose logs -f producer

# Apenas o consumer
docker compose logs -f consumer
```

## Tecnologias Utilizadas

- **Apache Kafka 3.4**: Streaming platform
- **Python 3.11**: Linguagem de desenvolvimento  
- **kafka-python**: Cliente Kafka para Python
- **Faker**: Geração de dados sintéticos
- **Docker**: Containerização
- **Docker Compose**: Orquestração de containers
