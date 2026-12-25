# TravelCorp — App Salesforce para agência de viagens

Projeto prático guiado da formação **Administração Salesforce**, desenvolvido por mim numa org Developer Edition, com IA como ferramenta de apoio à arquitetura, documentação e validação.

A TravelCorp controla clientes, destinos, pacotes de viagem, reservas e atividades turísticas. O app organiza esses dados com relacionamentos, fórmulas, totalização automática, regras de validação, layouts, list views, uma Lightning Record Page com Dynamic Forms, relatórios, um dashboard e permissões.

## Modelo de dados

```mermaid
erDiagram
    Destino__c ||--o{ Pacote_de_Viagem__c : "Master-Detail"
    Cliente__c ||--o{ Reserva__c : "Master-Detail"
    Pacote_de_Viagem__c ||--o{ Reserva__c : "Master-Detail"
    User ||--o{ Cliente__c : "Lookup"
    Pacote_de_Viagem__c ||--o{ Pacote_Atividade__c : "Lookup"
    Atividade_Turistica__c ||--o{ Pacote_Atividade__c : "Lookup"
```

| Objeto | Função | Campos principais |
|---|---|---|
| Cliente | Quem compra a viagem | CPF, E-mail, Data de Nascimento, Cliente VIP?, Idade (fórmula), Usuário responsável |
| Destino | Cidade/país de viagem | País, Continente, Pontos Turísticos, Ativo? |
| Pacote de Viagem | Produto vendido | Preço Base, Duração, Nível de Luxo, Preço Total (fórmula), Número de Reservas (roll-up) |
| Reserva | Venda de um pacote a um cliente | Numeração automática (R-0001), Data/Hora, Status, Valor Pago, Quantidade de membros |
| Atividade Turística | Passeio opcional | Duração Estimada, Custo Adicional |
| Pacote-Atividade | Objeto de junção (N:N) entre Pacote e Atividade | Ordem de Exibição, Inclusa por padrão? |

## Decisões de modelagem

- **Reserva como junção Master-Detail** entre Cliente e Pacote: uma reserva não existe sem cliente e pacote, e o Master-Detail permite o roll-up de reservas no pacote.
- **Pacote → Destino em Master-Detail**: todo pacote pertence a um destino.
- **Pacote-Atividade com Lookups**: uma atividade pode existir sozinha e ser usada em vários pacotes.
- **Idade**: `FLOOR((TODAY() - Data_de_Nascimento__c) / 365.2425)`.
- **Preço Total**: `Preco_Base__c * Duracao__c` (o material não definia o cálculo; escolhi preço por dia × duração).
- **Número de Reservas**: resumo de totalização (COUNT) das reservas do pacote.
- **Permission Set `TravelCorp_Admin`**: acesso aos objetos sem alterar perfis.

## Experiência no Lightning

- Aplicativo TravelCorp com navegação para os seis objetos, Relatórios e Painéis.
- List views com os campos mais úteis de cada objeto.
- Page Layouts organizados em seções, com campos editáveis e calculados.
- Listas relacionadas para navegar entre pacotes, reservas e atividades.
- Fórmulas e roll-up summaries apresentados como campos somente leitura.
- Lightning Record Page de Pacote de Viagem com Dynamic Forms: destaque com destino, nível de luxo, preço total e número de reservas, e seção de campos configurada direto na página.

![Record Page de Pacote de Viagem com Dynamic Forms](docs/images/travelcorp-record-page.png)

## Regras de validação

| Objeto | Regra | O que impede |
|---|---|---|
| Reserva | `Valor_Pago_Nao_Negativo` | Valor pago negativo |
| Reserva | `Reserva_Paga_Exige_Valor` | Marcar a reserva como Paga sem valor pago |
| Reserva | `Quantidade_Minima_de_Membros` | Reserva sem quantidade de membros ou com menos de 1 |
| Pacote de Viagem | `Duracao_Maior_Que_Zero` | Pacote sem duração ou com menos de 1 dia |

## Relatórios e dashboard

- **Reservas por Status**: relatório resumido com a quantidade de reservas em cada status.
- **Receita por Pacote**: relatório resumido com a soma do valor pago por pacote.
- **Visão Geral TravelCorp**: dashboard com os dois relatórios e a receita total.

![Dashboard Visão Geral TravelCorp](docs/images/travelcorp-dashboard.png)

## Dados de demonstração

Registros de teste: 3 destinos, 3 pacotes, 3 clientes, 4 atividades, 4 vínculos Pacote-Atividade e 3 reservas.

| Pacote | Preço Base × Duração | Preço Total | Nº de Reservas |
|---|---|---|---|
| Rio Essencial 5 dias | 450 × 5 | 2.250 | 2 |
| Paris Romântica 7 dias | 1.200 × 7 | 8.400 | 1 |
| Tóquio Cultural 10 dias | 900 × 10 | 9.000 | 0 |

![Registro de pacote no app TravelCorp](docs/images/travelcorp-registro-pacote.png)

## Como implantar numa org

```bash
sf org login web --alias travelcorp
sf project deploy start --source-dir force-app --target-org travelcorp
sf org assign permset --name TravelCorp_Admin --target-org travelcorp
python3 scripts/seed.py   # opcional: dados de teste
```

## Ferramentas

Salesforce Lightning, Object Manager, Salesforce CLI (`sf`), metadados Salesforce DX.

## Próximas etapas

Evoluir o app com automações simples, Flow e refinamento de permissões.
