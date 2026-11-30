import json, subprocess
def create(obj, **v):
    vals = ' '.join(f"{k}='{x}'" for k, x in v.items())
    r = subprocess.run(['sf','data','create','record','-s',obj,'-v',vals,'-o','travelcorp','--json'],capture_output=True,text=True)
    d = json.loads(r.stdout)
    if d.get('status') != 0: raise SystemExit(f'{obj}: {d.get("message")}')
    print(obj, d['result']['id']); return d['result']['id']
def sfjson(*args):
    return json.loads(subprocess.run(['sf', *args, '-o', 'travelcorp', '--json'], capture_output=True, text=True).stdout)['result']
username = sfjson('org', 'display')['username']
uid = sfjson('data', 'query', '-q', f"SELECT Id FROM User WHERE Username='{username}'")['records'][0]['Id']
rio = create('Destino__c', Name='Rio de Janeiro', Pais__c='Brasil', Continente__c='América do Sul', Pontos_Turisticos__c='Cristo Redentor, Pão de Açúcar, Praia de Copacabana', Ativo__c='true')
par = create('Destino__c', Name='Paris', Pais__c='França', Continente__c='Europa', Pontos_Turisticos__c='Torre Eiffel, Museu do Louvre, Arco do Triunfo', Ativo__c='true')
tok = create('Destino__c', Name='Tóquio', Pais__c='Japão', Continente__c='Ásia', Pontos_Turisticos__c='Shibuya, Templo Senso-ji, Monte Fuji', Ativo__c='true')
p1 = create('Pacote_de_Viagem__c', Name='Rio Essencial 5 dias', Destino__c=rio, Preco_Base__c='450', Duracao__c='5', Nivel_de_Luxo__c='Conforto')
p2 = create('Pacote_de_Viagem__c', Name='Paris Romântica 7 dias', Destino__c=par, Preco_Base__c='1200', Duracao__c='7', Nivel_de_Luxo__c='Luxo')
p3 = create('Pacote_de_Viagem__c', Name='Tóquio Cultural 10 dias', Destino__c=tok, Preco_Base__c='900', Duracao__c='10', Nivel_de_Luxo__c='Premium')
c1 = create('Cliente__c', Name='Ana Souza', CPF__c='123.456.789-00', Email__c='ana.souza@exemplo.com', Data_de_Nascimento__c='1990-05-12', Cliente_VIP__c='true', Usuario__c=uid)
c2 = create('Cliente__c', Name='Bruno Lima', CPF__c='987.654.321-00', Email__c='bruno.lima@exemplo.com', Data_de_Nascimento__c='1985-11-03', Cliente_VIP__c='false')
c3 = create('Cliente__c', Name='Carla Mendes', CPF__c='111.222.333-44', Email__c='carla.mendes@exemplo.com', Data_de_Nascimento__c='2000-02-20', Cliente_VIP__c='false')
a1 = create('Atividade_Turistica__c', Name='Passeio de bondinho no Pão de Açúcar', Duracao_Estimada__c='3', Custo_Adicional__c='180')
a2 = create('Atividade_Turistica__c', Name='Trilha da Pedra Bonita', Duracao_Estimada__c='4', Custo_Adicional__c='120')
a3 = create('Atividade_Turistica__c', Name='Cruzeiro no Rio Sena', Duracao_Estimada__c='1.5', Custo_Adicional__c='350')
a4 = create('Atividade_Turistica__c', Name='Aula de culinária japonesa', Duracao_Estimada__c='2.5', Custo_Adicional__c='400')
create('Pacote_Atividade__c', Pacote_de_Viagem__c=p1, Atividade_Turistica__c=a1, Ordem_de_Exibicao__c='1', Inclusa_por_Padrao__c='true')
create('Pacote_Atividade__c', Pacote_de_Viagem__c=p1, Atividade_Turistica__c=a2, Ordem_de_Exibicao__c='2', Inclusa_por_Padrao__c='false')
create('Pacote_Atividade__c', Pacote_de_Viagem__c=p2, Atividade_Turistica__c=a3, Ordem_de_Exibicao__c='1', Inclusa_por_Padrao__c='true')
create('Pacote_Atividade__c', Pacote_de_Viagem__c=p3, Atividade_Turistica__c=a4, Ordem_de_Exibicao__c='1', Inclusa_por_Padrao__c='true')
create('Reserva__c', Cliente__c=c1, Pacote_de_Viagem__c=p1, Data_da_Reserva__c='2026-12-01T10:00:00.000-03:00', Status_da_Reserva__c='Confirmada', Valor_Pago__c='2250', Quantidade_de_Membros__c='1')
create('Reserva__c', Cliente__c=c2, Pacote_de_Viagem__c=p1, Data_da_Reserva__c='2026-12-02T15:30:00.000-03:00', Status_da_Reserva__c='Pendente', Valor_Pago__c='0', Quantidade_de_Membros__c='2')
create('Reserva__c', Cliente__c=c3, Pacote_de_Viagem__c=p2, Data_da_Reserva__c='2026-12-03T09:00:00.000-03:00', Status_da_Reserva__c='Paga', Valor_Pago__c='8400', Quantidade_de_Membros__c='1')
