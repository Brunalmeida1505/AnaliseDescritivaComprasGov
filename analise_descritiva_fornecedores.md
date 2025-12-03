--------- Análise Fornecedores do Governo Federal ---------

##BASE DE DADOS 
|Compras Públicas do Governo Federal|
|Fornecedores ativos |
|Foram carregados contratos de 2025 para auxiliar nas análises|

###ANÁLISE DESCRITIVA DOS DADOS 

----DISTRIBUIÇÃO GEOGRAFICA----
 -------Total de Fornecedores por Região-------
       Regiao  quantidade
     Sudeste       25096
    Nordeste       10784
         Sul       10498
Centro-Oeste        8480
       Norte        4969

![Histograma Fornecedores por Região](fornecedores_regiao.png)

 -------Quantidade de Fornecedores por Estado------ 
ufSigla
SP    12522
RJ     6094
MG     5317
RS     4484
PR     3987
DF     3870
BA     2506
GO     2198
PE     2103
SC     2027
CE     1553
AM     1402
PA     1383
MS     1279
RN     1252
ES     1163
MT     1133
MA     1059
PB      990
RO      772
PI      571
TO      491
SE      429
AC      377
RR      327
AL      321
AP      217

 -------Os 10 Munícipios com Mais Fornecedores-------
 nomeMunicipio
São Paulo         6017
Rio de Janeiro    4449
BRASÍLIA          3870
Belo Horizonte    2162
Recife            1474
Curitiba          1461
Porto Alegre      1453
Salvador          1398
Goiânia           1257
Manaus            1216

 -------Os 10 Munícipios com Menos Fornecedores-------
 nomeMunicipio
Alagoa Grande       1
Nova Laranjeiras    1
Tombos              1
Alhandra            1
Itaobim             1
Francisco Sá        1
Marcelino Ramos     1
Forquilhinha        1
Xique-Xique         1
Ilhota              1

 -------Os 10 Municipios do Estado de Goiás com Mais Contratos-------
 ![Histograma Fornecedores por Munícipios do Estado de Goiás](fornecedores_go.png)

           nomeMunicipio  quantidade
28               Goiânia        1257
3   Aparecida de Goiânia         287
2               Anápolis         152
65        Senador Canedo          64
61             Rio Verde          56
38                 Jataí          39
22               Formosa          28
4              Aragarças          21
14               Catalão          20
20            Cristalina          19

--------Porcentagem de fornecedores em Goiás--------
3.67%

 -------CNPJ e Estado dos Fornecedores com mais de 1 Venda-------
 O intuito dessa análise e identificar em quais estados o governo costuma fazer recompra.
     niFornecedor  qtd_contratos ufSigla
0  00082024000137            190      DF
1  00938703000165            256      SP
2  02016440000162            166      RS
3  02558157000162            303      SP
4  03637436000184            180      SP
5  04380569000180            170      ES
6  05847630000110            376      SP
7  07797967000195            222      PR
8  33069212000850            272      SP
9  34274233000102            204      RJ

-----ATIVIDADE ECÔNOMICA-----
 -------As 10 Atividades Ecônomicas dos Fornecedores com Mais Contratos-------
 nomeCnae
ADMINISTRAÇÃO PÚBLICA EM GERAL                                                      297
ADMINISTRAÇÃO DE OBRAS                                                               72
AGENCIAMENTO DE ESPAÇOS PARA PUBLICIDADE, EXCETO EM VEÍCULOS DE COMUNICAÇÃO          35
ABATE DE AVES                                                                        17
AGENCIAMENTO DE CARGAS, EXCETO PARA O TRANSPORTE MARÍTIMO                            13
AGENTE DE PROPRIEDADE INDUSTRIAL                                                     10
AGENCIAMENTO DE PROFISSIONAIS PARA ATIVIDADES ESPORTIVAS, CULTURAIS E ARTÍSTICAS      6
ADMINISTRAÇÃO DA INFRA-ESTRUTURA PORTUÁRIA                                            3
ADMINISTRAÇÃO DE CONSÓRCIOS PARA AQUISIÇÃO DE BENS E DIREITOS                         2
ABATE DE PEQUENOS ANIMAIS                                                             1

 -------As 10 Atividades Ecônomicas dos Fornecedores com Menos Contratos-------
 nomeCnae
MANUTENÇÃO DE AERONAVES NA PISTA                                   1
NAVEGAÇÃO DE APOIO MARÍTIMO                                        1
OUTROS TRANSPORTES AQUAVIÁRIOS NÃO ESPECIFICADOS ANTERIORMENTE     1
SERVIÇOS DE ALINHAMENTO E BALANCEAMENTO DE VEÍCULOS AUTOMOTORES    1
COMÉRCIO VAREJISTA DE ANTIGÜIDADES                                 1
COMPANHIAS HIPOTECÁRIAS                                            1
DESIGN DE INTERIORES                                               1
ABATE DE PEQUENOS ANIMAIS                                          1
FABRICAÇÃO DE MALTE, INCLUSIVE MALTE UÍSQUE                        1
FABRICAÇÃO DE AÇÚCAR DE CANA REFINADO                              1

------PORTE DA EMPRESA-----
 -------Quantidade de Fornecedores por Porte da Empresa-------
 porteEmpresaNome
DEMAIS                      27361
EMPRESA DE PEQUENO PORTE    17861
MICROEMPRESA                14606

-----TIPO DE COMPRA-----
 -------Quantidade de Fornecedores por Modalidades de Compras------
                  nomeModalidadeCompra  quantidade
0                               Pregão       10859
1                      Inexigibilidade        3527
2                             Dispensa        2933
3                         Concorrência         517
4                        Não se Aplica         268
5  Regime Diferenciado de Contratações           3
6                     Tomada de Preços           2

![Histograma Fornecedores por Tipo de Compra](fornecedores_tipodecompra.png)

