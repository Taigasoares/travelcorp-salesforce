import os
from xml.sax.saxutils import escape as e
BASE = os.path.join(os.path.dirname(__file__), '..', 'force-app', 'main', 'default')
H = '<?xml version="1.0" encoding="UTF-8"?>\n'
NS = 'xmlns="http://soap.sforce.com/2006/04/metadata"'

def w(path, body):
    p = os.path.join(BASE, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(H + body + '\n')

OBJECTS = [
  # api, label, plural, name label, name type, autonumber fmt, sharing, desc, motif
  ('Cliente__c', 'Cliente', 'Clientes', 'Nome Completo', 'Text', None, 'ReadWrite', 'Clientes da agência TravelCorp', 'Custom15: People'),
  ('Destino__c', 'Destino', 'Destinos', 'Nome do Destino', 'Text', None, 'ReadWrite', 'Destinos turísticos oferecidos', 'Custom26: Flag'),
  ('Pacote_de_Viagem__c', 'Pacote de Viagem', 'Pacotes de Viagem', 'Nome do Pacote', 'Text', None, 'ControlledByParent', 'Pacotes de viagem vinculados a um destino', 'Custom20: Airplane'),
  ('Reserva__c', 'Reserva', 'Reservas', 'Nome da Reserva', 'AutoNumber', 'R-{0000}', 'ControlledByParent', 'Reservas de clientes em pacotes de viagem', 'Custom13: Box'),
  ('Atividade_Turistica__c', 'Atividade Turística', 'Atividades Turísticas', 'Nome da Atividade', 'Text', None, 'ReadWrite', 'Atividades turísticas que podem compor pacotes', 'Custom3: Sun'),
  ('Pacote_Atividade__c', 'Pacote-Atividade', 'Pacotes-Atividades', 'Número Pacote-Atividade', 'AutoNumber', 'PA-{0000}', 'ReadWrite', 'Objeto de junção entre Pacote de Viagem e Atividade Turística', 'Custom1: Heart'),
]

def picklist(vals):
    return '<valueSet><restricted>true</restricted><valueSetDefinition><sorted>false</sorted>' + ''.join(
        f'<value><fullName>{e(v)}</fullName><default>false</default><label>{e(v)}</label></value>' for v in vals) + '</valueSetDefinition></valueSet>'

F = {
 'Cliente__c': [
  ('CPF__c','CPF','<type>Text</type><length>14</length><unique>true</unique><externalId>false</externalId><caseSensitive>false</caseSensitive><inlineHelpText>Formato: 000.000.000-00</inlineHelpText>'),
  ('Email__c','E-mail','<type>Email</type><unique>false</unique><externalId>false</externalId>'),
  ('Data_de_Nascimento__c','Data de Nascimento','<type>Date</type>'),
  ('Cliente_VIP__c','Cliente VIP?','<type>Checkbox</type><defaultValue>false</defaultValue>'),
  ('Idade__c','Idade','<type>Number</type><precision>18</precision><scale>0</scale><formula>FLOOR((TODAY() - Data_de_Nascimento__c) / 365.2425)</formula><formulaTreatBlanksAs>BlankAsBlank</formulaTreatBlanksAs>'),
  ('Usuario__c','Usuário','<type>Lookup</type><referenceTo>User</referenceTo><relationshipName>Clientes</relationshipName><deleteConstraint>SetNull</deleteConstraint>'),
 ],
 'Destino__c': [
  ('Pais__c','País','<type>Picklist</type>'+picklist(['Brasil','Argentina','Chile','Peru','Estados Unidos','Canadá','México','Portugal','Espanha','França','Itália','Japão','Egito','África do Sul','Austrália'])),
  ('Continente__c','Continente','<type>Picklist</type>'+picklist(['América do Sul','América do Norte','América Central','Europa','Ásia','África','Oceania'])),
  ('Pontos_Turisticos__c','Pontos Turísticos','<type>LongTextArea</type><length>32768</length><visibleLines>5</visibleLines>'),
  ('Ativo__c','Ativo?','<type>Checkbox</type><defaultValue>true</defaultValue>'),
 ],
 'Pacote_de_Viagem__c': [
  ('Destino__c','Destino','<type>MasterDetail</type><referenceTo>Destino__c</referenceTo><relationshipName>Pacotes_de_Viagem</relationshipName><relationshipLabel>Pacotes de Viagem</relationshipLabel><relationshipOrder>0</relationshipOrder><reparentableMasterDetail>false</reparentableMasterDetail><writeRequiresMasterRead>false</writeRequiresMasterRead>'),
  ('Preco_Base__c','Preço Base','<type>Currency</type><precision>16</precision><scale>2</scale><inlineHelpText>Preço por dia, por pessoa</inlineHelpText>'),
  ('Duracao__c','Duração (dias)','<type>Number</type><precision>4</precision><scale>0</scale>'),
  ('Nivel_de_Luxo__c','Nível de Luxo','<type>Picklist</type>'+picklist(['Econômico','Conforto','Premium','Luxo'])),
  ('Preco_Total__c','Preço Total','<type>Currency</type><precision>18</precision><scale>2</scale><formula>Preco_Base__c * Duracao__c</formula><formulaTreatBlanksAs>BlankAsZero</formulaTreatBlanksAs><inlineHelpText>Preço Base x Duração (dias)</inlineHelpText>'),
  ('Numero_de_Reservas__c','Número de Reservas','<type>Summary</type><summaryForeignKey>Reserva__c.Pacote_de_Viagem__c</summaryForeignKey><summaryOperation>count</summaryOperation>'),
 ],
 'Reserva__c': [
  ('Cliente__c','Cliente','<type>MasterDetail</type><referenceTo>Cliente__c</referenceTo><relationshipName>Reservas</relationshipName><relationshipLabel>Reservas</relationshipLabel><relationshipOrder>0</relationshipOrder><reparentableMasterDetail>false</reparentableMasterDetail><writeRequiresMasterRead>false</writeRequiresMasterRead>'),
  ('Pacote_de_Viagem__c','Pacote de Viagem','<type>MasterDetail</type><referenceTo>Pacote_de_Viagem__c</referenceTo><relationshipName>Reservas</relationshipName><relationshipLabel>Reservas</relationshipLabel><relationshipOrder>1</relationshipOrder><reparentableMasterDetail>false</reparentableMasterDetail><writeRequiresMasterRead>false</writeRequiresMasterRead>'),
  ('Data_da_Reserva__c','Data da Reserva','<type>DateTime</type>'),
  ('Status_da_Reserva__c','Status da Reserva','<type>Picklist</type>'+picklist(['Pendente','Confirmada','Paga','Cancelada','Concluída'])),
  ('Valor_Pago__c','Valor Pago','<type>Currency</type><precision>16</precision><scale>2</scale>'),
  ('Quantidade_de_Membros__c','Quantidade de Membros','<type>Number</type><precision>3</precision><scale>0</scale>'),
 ],
 'Atividade_Turistica__c': [
  ('Duracao_Estimada__c','Duração Estimada (horas)','<type>Number</type><precision>4</precision><scale>1</scale>'),
  ('Custo_Adicional__c','Custo Adicional','<type>Currency</type><precision>16</precision><scale>2</scale>'),
 ],
 'Pacote_Atividade__c': [
  ('Pacote_de_Viagem__c','Pacote de Viagem','<type>Lookup</type><referenceTo>Pacote_de_Viagem__c</referenceTo><relationshipName>Pacotes_Atividades</relationshipName><relationshipLabel>Atividades do Pacote</relationshipLabel><deleteConstraint>SetNull</deleteConstraint>'),
  ('Atividade_Turistica__c','Atividade Turística','<type>Lookup</type><referenceTo>Atividade_Turistica__c</referenceTo><relationshipName>Pacotes_Atividades</relationshipName><relationshipLabel>Pacotes que incluem a atividade</relationshipLabel><deleteConstraint>SetNull</deleteConstraint>'),
  ('Ordem_de_Exibicao__c','Ordem de Exibição','<type>Number</type><precision>3</precision><scale>0</scale>'),
  ('Inclusa_por_Padrao__c','Inclusa por padrão?','<type>Checkbox</type><defaultValue>false</defaultValue>'),
 ],
}

for api, label, plural, nlabel, ntype, fmt, sharing, desc, motif in OBJECTS:
    nf = f'<nameField><label>{e(nlabel)}</label><type>{ntype}</type>' + (f'<displayFormat>{fmt}</displayFormat><startingNumber>1</startingNumber>' if fmt else '') + '</nameField>'
    w(f'objects/{api}/{api}.object-meta.xml', f'''<CustomObject {NS}>
<label>{e(label)}</label><pluralLabel>{e(plural)}</pluralLabel><description>{e(desc)}</description>
{nf}
<deploymentStatus>Deployed</deploymentStatus><sharingModel>{sharing}</sharingModel>
<enableActivities>true</enableActivities><enableHistory>true</enableHistory><enableReports>true</enableReports><enableSearch>true</enableSearch>
<enableBulkApi>true</enableBulkApi><enableSharing>true</enableSharing><enableStreamingApi>true</enableStreamingApi><enableFeeds>false</enableFeeds>
<allowInChatterGroups>false</allowInChatterGroups><compactLayoutAssignment>SYSTEM</compactLayoutAssignment><visibility>Public</visibility>
</CustomObject>''')
    w(f'objects/{api}/listViews/All.listView-meta.xml', f'<ListView {NS}><fullName>All</fullName><columns>NAME</columns>' +
      ''.join(f'<columns>{f[0]}</columns>' for f in F[api] if 'LongTextArea' not in f[2])[:2000] + '<filterScope>Everything</filterScope><label>Todos</label></ListView>')
    for fapi, flabel, body in F[api]:
        w(f'objects/{api}/fields/{fapi}.field-meta.xml', f'<CustomField {NS}><fullName>{fapi}</fullName><label>{e(flabel)}</label>{body}</CustomField>')
    w(f'tabs/{api}.tab-meta.xml', f'<CustomTab {NS}><customObject>true</customObject><motif>{motif}</motif></CustomTab>')

tabs = [o[0] for o in OBJECTS]
w('applications/TravelCorp.app-meta.xml', f'''<CustomApplication {NS}>
<label>TravelCorp</label><description>Gestão da agência de viagens TravelCorp</description>
<brand><headerColor>#0B5CAB</headerColor><shouldOverrideOrgTheme>false</shouldOverrideOrgTheme></brand>
<formFactors>Small</formFactors><formFactors>Large</formFactors><isNavAutoTempTabsDisabled>false</isNavAutoTempTabsDisabled>
<isNavPersonalizationDisabled>false</isNavPersonalizationDisabled><isNavTabPersistenceDisabled>false</isNavTabPersistenceDisabled>
<navType>Standard</navType>{''.join(f'<tabs>{t}</tabs>' for t in tabs)}<tabs>standard-report</tabs><tabs>standard-Dashboard</tabs>
<uiType>Lightning</uiType></CustomApplication>''')

op = ''.join(f'<objectPermissions><allowCreate>true</allowCreate><allowDelete>true</allowDelete><allowEdit>true</allowEdit><allowRead>true</allowRead><modifyAllRecords>true</modifyAllRecords><object>{t}</object><viewAllRecords>true</viewAllRecords></objectPermissions>' for t in tabs)
fp = ''
for api in tabs:
    for fapi, _, body in F[api]:
        if 'MasterDetail' in body: continue
        ro = '<formula>' in body or 'Summary' in body
        fp += f'<fieldPermissions><editable>{"false" if ro else "true"}</editable><field>{api}.{fapi}</field><readable>true</readable></fieldPermissions>'
ts = ''.join(f'<tabSettings><tab>{t}</tab><visibility>Visible</visibility></tabSettings>' for t in tabs)
w('permissionsets/TravelCorp_Admin.permissionset-meta.xml', f'''<PermissionSet {NS}>
<label>TravelCorp Admin</label><description>Acesso completo ao app TravelCorp</description><hasActivationRequired>false</hasActivationRequired>
<applicationVisibilities><application>TravelCorp</application><visible>true</visible></applicationVisibilities>
{fp}{op}{ts}</PermissionSet>''')
print('ok')
