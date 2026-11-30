import os, sys
sys.path.insert(0, os.path.dirname(__file__))
D = os.path.join(os.path.dirname(__file__), '..', 'force-app', 'main', 'default', 'layouts')
L = {
 'Cliente__c-Layout de Cliente': (['Name','CPF__c','Email__c','Usuario__c'], ['Data_de_Nascimento__c','Idade__c','Cliente_VIP__c'], {'Name','Usuario__c'},
   [('Reserva__c.Cliente__c', ['NAME','Data_da_Reserva__c','Status_da_Reserva__c','Valor_Pago__c'])]),
 'Destino__c-Layout de Destino': (['Name','Pais__c','Continente__c'], ['Ativo__c'], set(),
   [('Pacote_de_Viagem__c.Destino__c', ['NAME','Duracao__c','Nivel_de_Luxo__c','Preco_Total__c','Numero_de_Reservas__c'])], ['Pontos_Turisticos__c']),
 'Pacote_de_Viagem__c-Layout de Pacote de Viagem': (['Name','Destino__c','Nivel_de_Luxo__c','Duracao__c'], ['Preco_Base__c','Preco_Total__c','Numero_de_Reservas__c'], set(),
   [('Reserva__c.Pacote_de_Viagem__c', ['NAME','Data_da_Reserva__c','Status_da_Reserva__c','Quantidade_de_Membros__c','Valor_Pago__c']),
    ('Pacote_Atividade__c.Pacote_de_Viagem__c', ['NAME','Atividade_Turistica__c','Ordem_de_Exibicao__c','Inclusa_por_Padrao__c'])]),
 'Reserva__c-Layout de Reserva': (['Name','Cliente__c','Pacote_de_Viagem__c','Quantidade_de_Membros__c'], ['Data_da_Reserva__c','Status_da_Reserva__c','Valor_Pago__c'], set(), []),
 'Atividade_Turistica__c-Layout de Atividade Turística': (['Name','Duracao_Estimada__c'], ['Custo_Adicional__c'], set(),
   [('Pacote_Atividade__c.Atividade_Turistica__c', ['NAME','Pacote_de_Viagem__c','Ordem_de_Exibicao__c','Inclusa_por_Padrao__c'])]),
 'Pacote_Atividade__c-Layout de Pacote-Atividade': (['Name','Pacote_de_Viagem__c','Atividade_Turistica__c'], ['Ordem_de_Exibicao__c','Inclusa_por_Padrao__c'], set(), []),
}
RO = {'Idade__c','Preco_Total__c','Numero_de_Reservas__c'}
REQ = {'Cliente__c-Layout de Cliente':{'Name'}, 'Destino__c-Layout de Destino':{'Name'}, 'Pacote_de_Viagem__c-Layout de Pacote de Viagem':{'Name','Destino__c'},
       'Reserva__c-Layout de Reserva':{'Cliente__c','Pacote_de_Viagem__c'}, 'Atividade_Turistica__c-Layout de Atividade Turística':{'Name'}, 'Pacote_Atividade__c-Layout de Pacote-Atividade':set()}
AUTONAME = {'Reserva__c-Layout de Reserva','Pacote_Atividade__c-Layout de Pacote-Atividade'}
def item(n, f):
    b = 'Readonly' if f in RO or (f == 'Name' and n in AUTONAME) else ('Required' if f in REQ[n] else 'Edit')
    return f'<layoutItems><behavior>{b}</behavior><field>{f}</field></layoutItems>'
def col(n, fs): return '<layoutColumns>' + ''.join(item(n, f) for f in fs) + '</layoutColumns>'
for n, v in L.items():
    c1, c2, _, rls = v[:4]; extra = v[4] if len(v) > 4 else []
    s = f'<layoutSections><customLabel>true</customLabel><detailHeading>true</detailHeading><editHeading>true</editHeading><label>Informações</label>{col(n,c1)}{col(n,c2)}<style>TwoColumnsTopToBottom</style></layoutSections>'
    if extra:
        s += f'<layoutSections><customLabel>true</customLabel><detailHeading>true</detailHeading><editHeading>true</editHeading><label>Detalhes</label>{col(n,extra)}<style>OneColumn</style></layoutSections>'
    s += ('<layoutSections><customLabel>true</customLabel><detailHeading>true</detailHeading><editHeading>false</editHeading><label>Informações do Sistema</label>'
          '<layoutColumns><layoutItems><behavior>Readonly</behavior><field>CreatedById</field></layoutItems><layoutItems><behavior>Readonly</behavior><field>OwnerId</field></layoutItems></layoutColumns>'
          '<layoutColumns><layoutItems><behavior>Readonly</behavior><field>LastModifiedById</field></layoutItems></layoutColumns><style>TwoColumnsTopToBottom</style></layoutSections>')
    if n.startswith(('Pacote_de_Viagem__c','Reserva__c')):  # detail objects have no OwnerId
        s = s.replace('<layoutItems><behavior>Readonly</behavior><field>OwnerId</field></layoutItems>', '')
    r = ''.join('<relatedLists>' + ''.join(f'<fields>{f}</fields>' for f in fs) + f'<relatedList>{rl}</relatedList></relatedLists>' for rl, fs in rls)
    r += '<relatedLists><relatedList>RelatedHistoryList</relatedList></relatedLists>'
    open(os.path.join(D, n + '.layout-meta.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<Layout xmlns="http://soap.sforce.com/2006/04/metadata">' + s + r +
        '<showEmailCheckbox>false</showEmailCheckbox><showHighlightsPanel>false</showHighlightsPanel><showInteractionLogPanel>false</showInteractionLogPanel>'
        '<showRunAssignmentRulesCheckbox>false</showRunAssignmentRulesCheckbox><showSubmitAndAttachButton>false</showSubmitAndAttachButton></Layout>\n')
print('ok')
