import streamlit as st

from portal_theme import render_portal

# 1. Configuração da página e Favicon
st.set_page_config(
    page_title="Intranet MRC Imóveis", 
    page_icon="https://raw.githubusercontent.com/mrcimoveis-coder/portal-intranet/main/logo.jpeg", 
    layout="wide"
)

# 2. Ocultar menus padrão do Streamlit
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.block-container {
    padding-top: 0rem; padding-bottom: 0rem; padding-left: 0rem; padding-right: 0rem;
    max-width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Manual de consulta sem novo login; os sistemas e o portal mantêm sua autenticação.
MANUAL_FINANCEIRO = "# Manual do Financeiro MRC\n\nO Financeiro MRC acompanha receitas, despesas, obrigações e disponibilidades da empresa. Acesse o módulo pelo portal da intranet, entre com seu usuário e confira o ano selecionado antes de consultar ou alterar dados. O aplicativo registra as informações no Google Sheets `Financeiro_MRC`.\n\n**Escopo desta revisão.** Instruções conferidas com a revisão `88368e4` do Financeiro MRC, incluindo a projeção contínua entre anos e o abatimento da reserva de juros já formada.\n\n## Rotina de trabalho\n\n1. Em **Novo lançamento** ou **Forecast**, registre os valores previstos e revise o vencimento.\n2. Em **Pendências**, informe os pagamentos e recebimentos conforme forem ocorrendo.\n3. Em **Saldos**, atualize o saldo real das contas após conferir os extratos.\n4. Em **Resumo**, acompanhe a sobra ou falta projetada, os valores ainda abertos e as metas do ano.\n5. Em **Histórico**, confira os valores realizados e corrija baixas quando necessário. Use **Receitas e Despesas** para detalhar o peso de cada categoria.\n\n### Como ler os valores\n\n| Campo | O que representa |\n| --- | --- |\n| Previsto | Valor planejado para o lançamento. |\n| Realizado | Valor pago ou recebido acumulado. Para baixas legadas reconhecidas como quitadas sem valor realizado informado, o sistema usa o valor previsto. |\n| Pendente | Parcela que ainda falta pagar ou receber de um lançamento aberto. A baixa integral encerra a pendência mesmo que o valor final seja diferente do previsto. |\n| Saldo bancário | Posição real informada em **Saldos**. Atualize após conferir os movimentos ocorridos. |\n| Sobra projetada | Estimativa baseada na posição bancária, nos lançamentos abertos e nos ajustes aplicáveis. |\n| Total distribuível | Estimativa para distribuição após considerar as reservas e obrigações aplicáveis. |\n\nExemplo. Uma despesa aberta de R$ 1.000 com R$ 600 pagos fica com R$ 600 realizados e R$ 400 pendentes. Se o fornecedor aceitar R$ 600 como quitação final, mantenha o valor realizado e encerre o lançamento. A pendência será zerada. Ao atualizar o saldo bancário pelo extrato, os R$ 600 pagos já estarão refletidos na posição real.\n\nA competência organiza os relatórios por mês e ano. Os controles anuais usam o ano selecionado, e o ano corrente acompanha a virada do calendário. Confira a competência antes de comparar meses ou gerar ocorrências futuras.\n\n## Resumo\n\nUse **Resumo** para consultar os saldos, a projeção e as metas do ano selecionado. Consulte **Receitas e despesas realizadas até o momento** para ver o consolidado mensal e abrir o detalhamento de um mês. Consulte **Valores que ainda faltam** para verificar o que permanece em aberto.\n\nAs retiradas aparecem separadas na leitura do resultado. Na projeção mensal, o resultado operacional considera receitas e despesas operacionais conforme a classificação por natureza usada pelo aplicativo. O movimento de caixa previsto também considera as retiradas programadas. A aba **Retiradas** registra a série histórica dos valores por sócio.\n\n### Escolher o horizonte na barra lateral\n\nNa barra lateral, abaixo de **Sair**, use **Horizonte da projeção** para escolher **Projeção contínua** ou **Ano selecionado**.\n\n| Opção | Leitura do resultado |\n| --- | --- |\n| Projeção contínua | Parte do saldo bancário atualizado e considera os valores ainda abertos do Forecast até o mês escolhido em **Projetar até**, atravessando os anos. |\n| Ano selecionado | Consulta anual vinculada a **Ano do forecast**. Um exercício futuro usa saldo-base zero e mostra o movimento previsto daquele exercício. |\n\nEm dezembro, a projeção contínua abre inicialmente até dezembro do ano seguinte. Você pode escolher janeiro para acompanhar somente a passagem de ano ou outro mês para ampliar o planejamento. O cartão identifica o término como **Sobra / falta até MM/AAAA**.\n\nPara entender o efeito de uma alteração em 2027 enquanto ainda estiver em 2026, escolha um horizonte que inclua o vencimento alterado. Confira o Forecast de todo o período, incluindo receitas, despesas e retiradas. A projeção usa as previsões cadastradas e pode ficar incompleta quando faltarem ocorrências.\n\n### Como a projeção contínua calcula o caixa\n\nO cálculo começa no saldo bancário atualizado e acrescenta os recebimentos pendentes, deduzindo despesas e retiradas pendentes até o horizonte. O fluxo mensal segue o **Vencimento**. Quando ele estiver vazio, usa a **Competência**. Pendências vencidas do Forecast entram no primeiro mês da projeção. A competência continua identificando o mês de referência dos relatórios e das séries.\n\nA tabela **Valores que ainda faltam até MM/AAAA** mostra os movimentos do período. A tabela e o gráfico **Evolução do saldo bancário projetado** mostram o saldo bancário antes das deduções de reservas e obrigações. O cartão de sobra ou falta já desconta as reservas atuais e os ajustes aplicáveis. Consulte as legendas para conferir os totais protegidos e os acertos.\n\nA projeção contínua consulta os lançamentos do Forecast. Os controles próprios de Obras, Acertos e reservas entram pelos ajustes já previstos pelo aplicativo. Confira cada registro na sua origem quando investigar uma diferença.\n\n### Registrar antecipações\n\nPara uma receita ou despesa futura paga ou recebida antecipadamente, abra o lançamento de origem e registre a baixa integral ou parcial. Preserve a competência que identifica a obrigação ou receita e confira o vencimento de qualquer parcela ainda pendente. Atualize **Saldos** de acordo com o extrato.\n\nExemplo. Uma despesa de janeiro de R$ 1.000 foi paga integralmente em dezembro. A posição bancária atualizada já reflete essa saída e a baixa zera a parcela pendente. Se apenas R$ 400 foram pagos, informe R$ 400 no realizado acumulado. A projeção considera os R$ 600 restantes.\n\nRevise individualmente as compensações que tenham sido criadas anteriormente em **Saldos** para representar antecipações. Confira sua finalidade e o lançamento original antes de ajustar o valor.\n\n### Entender a reserva das cauções\n\nA base de cauções do cartão principal considera a projeção de dezembro do **ano corrente** fornecida pela Gestão de Cauções. Essa é a referência chamada **Reserva de cauções atual** na tela. A **Reserva protegida de juros de cauções**, informada manualmente em **Saldos**, também integra as reservas protegidas do cartão principal.\n\nA seção **Reserva de cauções e crescimento previsto** mostra o valor complementar que falta reservar.\n\n| Campo | Como interpretar |\n| --- | --- |\n| Reserva de cauções atual | Referência de dezembro do ano corrente, obtida na Gestão de Cauções. |\n| Variação prevista das cauções | Diferença entre a projeção de dezembro do ano final escolhido e a referência de dezembro do ano corrente. Aparece na legenda. |\n| Reserva de juros já protegida nos Saldos | Valor que você já separou para cobrir essa variação. Aparece na legenda e já está deduzido no cartão principal. |\n| Falta proteger para as cauções até MM/AAAA | Variação prevista menos a reserva de juros já formada, com resultado mínimo de zero. |\n| Sobra / falta após completar a proteção das cauções | Sobra ou falta principal menos o valor complementar que ainda falta proteger. |\n\nExemplo de conferência. Para uma variação prevista de **R$ 45.154,20** e uma reserva de juros de **R$ 45.000,00** já formada, o complemento é **R$ 154,20**. Se o cartão principal indicar falta de R$ 1.371,51, o resultado após completar a proteção será falta de R$ 1.525,71. Esses valores ilustram a fórmula e mudam conforme a base e o Forecast.\n\nQuando a reserva formada já cobre o crescimento, **Falta proteger** mostra zero. Se a consulta da projeção futura estiver indisponível, a estimativa complementar aparece como **Indisponível**. Na falha da consulta da reserva atual, a tela informa o uso do último valor salvo.\n\nA comparação das cauções usa dezembro do ano final escolhido, inclusive quando **Projetar até** terminar em outro mês daquele ano. Os acertos particulares são apurados até o mês do horizonte e as reservas ativas de imóveis também reduzem a sobra.\n\n### Proceder na virada do ano\n\n**Antes do fechamento de dezembro**\n\n1. Prepare o Forecast do próximo ano e confira valores, vencimentos, receitas, despesas e retiradas.\n2. Registre os pagamentos e recebimentos ocorridos, incluindo antecipações de lançamentos futuros.\n3. Atualize os saldos bancários pelo extrato e confira as pendências vencidas.\n4. Na projeção contínua, escolha o mês final desejado e confira a reserva de cauções, o valor já protegido e quanto ainda falta proteger.\n\n**Ao entrar em janeiro**\n\n1. Confira o ano corrente e o horizonte mostrado na barra lateral. A projeção contínua passa a começar no novo mês e usa o saldo bancário atualizado.\n2. Confirme que a integração com a Gestão de Cauções está funcionando e que **Reserva de cauções atual** passou a indicar o novo ano. Se a tela avisar que usa o último valor salvo, confira a sincronização antes de ajustar a reserva de juros.\n3. Concilie a reserva de juros acumulada para a virada com o aumento incorporado à nova base das cauções. Ajuste manualmente em **Saldos** a parcela que foi absorvida. Quando todo o valor formado se destinava à virada recém-concluída e já estiver incorporado, zere esse campo.\n4. Comece a informar no mesmo campo a proteção formada para o próximo fechamento. Em janeiro de 2027, a nova formação será para dezembro de 2027.\n5. Confira novamente os cartões principal e complementar. As pendências do Forecast continuam acompanhadas e os lançamentos quitados permanecem no histórico.\n\n**A base anual das cauções muda automaticamente com o calendário. O saldo manual da reserva de juros precisa ser conciliado e ajustado por você.** O ajuste deve acompanhar a incorporação da reserva à nova base. Uma eventual sobra da reserva formada precisa ser conferida nessa conciliação.\n\nPara o exemplo da passagem de 2026 para 2027, a referência de cauções passa de dezembro de 2026 para dezembro de 2027. Com o horizonte mantido em dezembro de 2027, o crescimento separado é zero. Ao ampliar o horizonte para 2028, a tela passa a calcular o crescimento de 2027 para 2028 e abate a nova reserva de juros já formada.\n\n## Novo lançamento\n\n1. Escolha **Receita** ou **Despesa** e descreva o lançamento.\n2. Informe categoria, vencimento, moeda e valor previsto. Preencha natureza, envolvido, conta e observações conforme o caso.\n3. Em **Situação do lançamento**, selecione **Enviar para pendências** para um movimento futuro ou **Já pago / recebido** para um movimento que já ocorreu e já está refletido no saldo bancário.\n4. Clique em **Salvar lançamento**. Confira o registro em **Pendências** ou **Histórico**, de acordo com a situação escolhida.\n\nA descrição pode detalhar fornecedor, serviço ou referência. Use **Envolvido** para identificar a pessoa ou empresa que você quer filtrar. Em USD, o sistema calcula o valor em reais com a cotação aplicável e os parâmetros configurados.\n\n## Pendências\n\n1. Selecione o mês e filtre pelo tipo de lançamento, se necessário.\n2. Para uma baixa parcial, atualize **Pago / recebido acumulado** com a soma de tudo que já foi pago ou recebido. Se já constam R$ 200 e você pagou outros R$ 150, informe R$ 350.\n3. Quando a obrigação estiver quitada ou o recebimento concluído, confira o valor acumulado e marque **Encerrar**.\n4. Clique em **Salvar alterações do mês** e confira o saldo real da conta.\n\nA coluna **A pagar / receber** mostra a diferença ainda aberta. Se você corrigir o valor previsto de uma recorrência, a opção **Aplicar mudanças no valor previsto também aos meses seguintes da mesma série** propaga a alteração aos meses seguintes. Use-a quando o novo valor valer para a série.\n\n## Forecast e matriz anual\n\n### Programar ocorrências\n\nEm **Programar lançamentos futuros**, informe nome, tipo, categoria, valor por ocorrência, primeiro vencimento, periodicidade, quantidade, dia de vencimento e natureza. Complete envolvido, conta e observações quando aplicável. Use **Criar forecast** para gerar a série mensal, trimestral, semestral ou anual. Cada ocorrência pode ser baixada individualmente.\n\n### Editar a matriz\n\nNa **Matriz anual**, cada linha organiza uma série ou um lançamento, com colunas de janeiro a dezembro. Os valores mensais representam o que está pendente. Para alterar uma previsão, edite o mês correspondente e salve a matriz. Ao editar a identificação da linha, como categoria, descrição ou envolvido, a alteração pode alcançar as ocorrências da série representadas na matriz. Revise a linha inteira antes de salvar.\n\nUse **Alterar valores a partir de um mês** quando o novo valor passar a valer dali em diante para a mesma série. Use o **Resumo mensal do forecast** e o **Fechamento anual** para conferir o efeito das alterações.\n\n### Preparar o ano seguinte\n\nEm **Preparar forecast**, revise as sugestões geradas a partir do ano de referência. Confira descrição, categoria, valor, periodicidade, primeiro vencimento e número de ocorrências. Selecione **Aprovar** para gerar os lançamentos, **Não incluir** para recusar ou **Pendente** para continuar a revisão depois. Clique em **Salvar rascunho e processar decisões**. Depois da aprovação, confira o ano de destino.\n\n## Painel e categorias\n\n### Consultar o painel\n\n1. Selecione o ano e abra **Receitas e Despesas**.\n2. Escolha um ou mais meses. Sem seleção, o painel considera o ano selecionado.\n3. Escolha **Despesa** ou **Receita** e alterne entre **Realizado** e **Pendente**. Use **Natureza** para separar, por exemplo, itens operacionais e retiradas.\n4. Refine por **Categoria**, **Envolvido** ou **Buscar descrição**.\n5. Confira **Total do período**, **Total filtrado** e **Participação no período**. O total do período considera mês, tipo, natureza e a visão escolhida. O total filtrado aplica também categoria, envolvido e busca.\n\nO gráfico empilha as categorias por mês. A tabela de categorias mostra a participação no total do período, e a lista **Lançamentos** mostra a competência, categoria, categoria original, histórico, envolvido, natureza e valores. Para comparar o peso de uma despesa com o total geral de despesas, deixe o filtro **Natureza** sem seleção. Para calcular sua participação entre despesas operacionais, filtre a natureza antes de escolher a categoria.\n\nO painel consulta os lançamentos do Financeiro e o histórico correspondente. Obras, vendas, acertos e retiradas mantidos exclusivamente nos respectivos controles têm consultas próprias. Uma retirada programada como lançamento aparece no painel pela sua natureza.\n\n### Escolher ou criar uma categoria\n\nO **Tipo** identifica se o lançamento é receita ou despesa. A **Categoria** identifica o grupo, como **SALÁRIO**, **GESTÃO - TI**, **COMISSÕES**, **BANCO** ou **IMPOSTOS**. A **Natureza** informa o tratamento do lançamento, como **Operacional** ou retirada. O **Histórico** guarda a descrição livre.\n\n- Em **Novo lançamento** e **Programar lançamentos futuros**, selecione uma categoria existente. Para criar uma, selecione **Criar nova categoria**, preencha **Nome da nova categoria** e salve.\n- Ao tentar salvar sem categoria válida, o sistema bloqueia o lançamento. Se reconhecer a descrição, mostra uma sugestão para você selecionar ou substituir.\n- Para usar uma categoria nova na matriz ou na revisão do ano seguinte, abra **Cadastrar categoria para a matriz e as sugestões**, cadastre o nome e volte à linha para selecioná-lo.\n- Novas linhas ou ocorrências na matriz e sugestões aprovadas no Forecast precisam de categoria cadastrada. Uma correção de categoria no **Histórico** também exige um nome cadastrado.\n\n### Revisar séries e lançamentos antigos\n\nNo Forecast, abra **Sugestões para classificar séries existentes**. A lista mostra a descrição, a categoria atual e a sugestão, quando houver. Selecione a categoria na matriz e salve para aplicá-la à série representada. Por exemplo, confira se **Telefone Net** corresponde a **INTERNET E TELEFONIA** e se **Superlogica - Software** corresponde a **GESTÃO - TI**.\n\nCategorias antigas sem correspondência no catálogo aparecem no painel como **A classificar**. A coluna **Categoria original** ajuda na conferência. Use **Histórico** para corrigir individualmente um lançamento baixado. A importação inicial em **Configurações** grava a categoria do arquivo. Revise as categorias do arquivo antes da importação.\n\n## Obras\n\nEm **Obras do mês e pendências anteriores**, consulte obras em andamento e obrigações anteriores. Para cadastrar, informe a identificação da obra, a competência, o valor cobrado e o custo previsto. Registre recebimentos do cliente e pagamentos ao prestador conforme ocorrerem. Use os campos de prestador e PIX quando aplicável.\n\nO resultado mensal acompanha o lucro previsto por competência. O valor ainda devido aos prestadores alimenta **Acertos de obras pendentes** em **Saldos**. Atualize a posição bancária manualmente depois de conferir o pagamento ou recebimento no extrato.\n\n## Vendas\n\nEm **Vendas e comissões**, cadastre a venda e mantenha os valores, as comissões e o andamento atualizados. Consulte **Vendas do mês e pendências anteriores** para acompanhar os registros em aberto e **Resumo de faturamento** para a visão mensal. Uma venda pendente fica no controle comercial. Quando receber, registre a realização no controle e atualize o saldo da conta conforme o extrato.\n\n## Retiradas\n\nSelecione o ano e registre, por mês e por sócio, **Pró-labore**, **Retirada de lucros** e **Retirada adicional**. Clique em **Salvar retiradas** e confira o total e a média no resumo. Esta aba é um controle histórico. As saídas já ocorridas estão refletidas nos saldos bancários quando estes são atualizados pelo extrato. Para uma retirada futura que precisa entrar na projeção, consulte ou programe o lançamento com a natureza correspondente no Forecast.\n\n## Saldos e reservas\n\nAtualize **Saldos bancários e investimentos em reais** com a posição das contas. Confira também os ajustes que afetam a distribuição.\n\n| Controle | Como interpretar |\n| --- | --- |\n| Superlógica | Representa repasses a clientes. Um saldo positivo reduz a distribuição estimada. Um saldo negativo aumenta a estimativa. |\n| Boletos pagos adiantados | Um saldo positivo reduz a distribuição estimada. |\n| Acertos de obras pendentes | Vem automaticamente do saldo a pagar aos prestadores registrado em **Obras**. |\n| Reserva em dólar | Informe o valor em USD e escolha **PTAX automática** ou **Cotação manual**. Confira a cotação e o equivalente em reais. |\n| Reserva para juros de cauções | Informe o valor em **Saldos**. A reserva fica protegida da distribuição. |\n\nEm **Configurações**, confira a integração com a Gestão de Cauções. Se estiver temporariamente indisponível, o aplicativo informa o uso do valor manual salvo até a próxima sincronização. A reserva de juros é um controle separado.\n\n## Histórico e correções\n\nConsulte **Histórico consolidado mensal**, **Lançamentos históricos** e **Diferenças de lançamentos encerrados**. O histórico reúne o realizado e preserva a consulta a pendências antigas.\n\nPara corrigir uma baixa, localize **Corrigir receita ou despesa já baixada**, selecione o registro e confira a descrição, a categoria, a natureza, o valor e a data de quitação. Marque **Reabrir este lançamento como pendente** se a parte ainda não realizada precisar voltar à projeção. Informe o motivo e salve. Quando for necessário excluir um lançamento incorreto, use a opção de exclusão e informe o motivo. O sistema arquiva uma cópia e registra a operação para rastreabilidade. Confira a posição bancária separadamente quando a correção envolver dinheiro já movimentado.\n\n## Acertos\n\n- **Empréstimos.** Registre os movimentos no controle da contraparte e confira o saldo em aberto. O controle com Marcos Veloso oferece o registro de juros de 1%. Os saldos de empréstimos são posições variáveis.\n- **Acertos particulares.** Selecione a competência do sócio e informe a data real. Despesas pagas pessoalmente entram com valor positivo a reembolsar. Créditos, receitas e acertos no salário entram com valor negativo. Ao encerrar a competência, o saldo residual segue para a seguinte. Saldo positivo reduz a sobra projetada e saldo negativo aumenta a sobra até a regularização.\n- **Reservas de imóveis.** Registre pretendente, imóvel, valor e observação. A reserva ativa reduz a sobra projetada. Encerre a reserva quando resolvida e consulte o registro no histórico de reservas.\n\n## Configurações\n\n### Reservas e distribuição\n\nConfira os parâmetros de reservas e os percentuais dos sócios. Os dois percentuais devem somar 100%. Salve e verifique **Distribuição estimada no final do ano**. O total distribuível é uma projeção sujeita à atualização dos saldos, das reservas e das obrigações.\n\n### Metas anuais\n\nSelecione o ano e cadastre o nome da meta, data da reunião, tipo de apuração e valor-alvo. As opções incluem receitas realizadas no ano, receitas realizadas no mês, renda mensal estabilizada informada manualmente e apuração manual. Quando aplicável, use **Filtro do lançamento** para restringir as receitas consideradas. Confira o resultado em **Resumo**.\n\n### Importação inicial\n\nUse **Importar previsão** para carregar a previsão inicial em CSV separado por ponto e vírgula ou TSV separado por tabulação, com todas as colunas esperadas pelo aplicativo. O importador ignora IDs já existentes na base. Revise o arquivo, os IDs, os anos e as categorias, confira a contagem de novas linhas e selecione **Importar novas linhas**.\n\n## Administração do aplicativo\n\nO aplicativo é publicado no Streamlit e usa uma conta de serviço para acessar o Google Sheets. Configure `gcp_service_account` e os usuários em **Secrets** do Streamlit. Use credenciais próprias de cada ambiente e mantenha os valores reais fora do repositório.\n\n```toml\n[usuarios_financeiro]\nusuario1 = \"defina-uma-senha-nova\"\nusuario2 = \"defina-outra-senha-nova\"\n```\n\nNa inicialização, o sistema prepara as abas e os campos de que precisa na planilha. A aba `Categorias_Financeiras` guarda as categorias cadastradas pela equipe.\n\n## Referências\n\n- [Financeiro MRC na intranet](https://financeiro-mrc-mrcimoveis.streamlit.app/)\n- [Código conferido nesta revisão](https://github.com/mrcimoveis-coder/financeiro-mrc/commit/88368e4a9b2d22adb8524ba7e8e0357cded6bf43)\n- [PR do painel e das categorias](https://github.com/mrcimoveis-coder/financeiro-mrc/pull/1)\n"

if st.query_params.get("manual") == "financeiro":
    st.markdown("<style>.block-container {padding: 2rem 5vw !important; max-width: 1200px !important;}</style>", unsafe_allow_html=True)
    if st.button("← Voltar à intranet"):
        del st.query_params["manual"]
        st.rerun()
    st.markdown(MANUAL_FINANCEIRO)
    st.stop()

# ==========================================
# 3. LISTA DE USUÁRIOS E SENHAS
# ==========================================
USUARIOS = {
    str(usuario): str(senha)
    for usuario, senha in st.secrets["usuarios"].items()
}

if "autenticado_intranet" not in st.session_state:
    st.session_state.autenticado_intranet = False

# ==========================================
# 4. TELA DE LOGIN INDIVIDUALIZADA
# ==========================================
if not st.session_state.autenticado_intranet:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.image("https://raw.githubusercontent.com/mrcimoveis-coder/portal-intranet/main/logo.jpeg", width=260)
        st.title("🔒 Acesso à Intranet")
        st.write("Portal restrito aos colaboradores da MRC Imóveis.")
        
        usuario_input = st.text_input("Usuário (Login):").lower().strip()
        senha_input = st.text_input("Senha:", type="password")
        
        if st.button("Entrar", type="primary", use_container_width=True):
            if usuario_input in USUARIOS and USUARIOS[usuario_input] == senha_input:
                st.session_state.autenticado_intranet = True
                st.rerun()
            else:
                st.error("❌ Usuário ou senha incorretos.")
    st.stop()

# ==========================================
# 5. DASHBOARD PRINCIPAL
# ==========================================
html_intranet = """
<style>
:root {
    --primary-red: #C4001A;
    --primary-hover: #900013;
    --dark-gray: #2B2B2B;
    --silver-gray: #6C757D;
    --light-bg: #F4F6F8;
    --card-bg: #FFFFFF;
}
#intranet-wrapper {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background-color: var(--light-bg);
    color: var(--dark-gray);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
}
.header-custom {
    background-color: #ffffff;
    border-bottom: 3px solid var(--primary-red);
    padding: 1.2rem 2rem;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}
.header-content-custom {
    max-width: 1200px; margin: 0 auto; display: flex; align-items: center; gap: 15px;
}
.header-content-custom img { max-height: 70px; width: auto; }
.portal-title-custom { font-size: 1.35rem; font-weight: 700; color: var(--dark-gray); border-left: 2px solid var(--silver-gray); padding-left: 15px; }
.main-custom { max-width: 1200px; margin: 40px auto; padding: 0 20px; flex: 1; width: 100%; }

/* Layout Base */
.dashboard-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 35px; align-items: start; }

/* Estilo do Menu Sanfona */
details.topic-column { background-color: transparent; }
summary.topic-header {
    cursor: pointer; list-style: none; position: relative;
    padding-bottom: 8px; border-bottom: 2px solid #E2E8F0; margin-bottom: 15px; outline: none;
}
summary.topic-header::-webkit-details-marker { display: none; }
summary.topic-header::after {
    content: '▼'; position: absolute; right: 5px; top: 5px;
    font-size: 12px; color: var(--primary-red); transition: transform 0.3s ease;
}
details[open] summary.topic-header::after { transform: rotate(180deg); }
.topic-header h2 { font-size: 1.3rem; color: var(--dark-gray); display: inline-block; margin: 0 0 5px 0;}
.topic-header p { color: var(--silver-gray); font-size: 0.85rem; margin: 0; padding-right: 20px;}

/* Cartões de Acesso */
.compact-card {
    text-decoration: none; background-color: var(--card-bg); border-top: 4px solid var(--primary-red);
    border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); padding: 15px;
    display: flex; align-items: center; justify-content: space-between; transition: all 0.2s; margin-bottom: 15px;
}
.compact-card:hover { transform: translateY(-3px); box-shadow: 0 5px 12px rgba(0,0,0,0.1); }
.compact-card-left { display: flex; align-items: center; gap: 12px; }
.compact-icon { font-size: 22px; background-color: #F8FAFC; padding: 8px; border-radius: 6px; min-width: 42px; text-align: center; }
.compact-info { display: flex; flex-direction: column; }
.compact-title { color: var(--dark-gray); font-weight: 600; font-size: 14px; }
.compact-subtitle { color: var(--silver-gray); font-size: 11.5px; margin-top: 3px; line-height: 1.2; }
.compact-action { color: var(--primary-red); font-size: 12px; font-weight: bold; white-space: nowrap; margin-left: 10px; }
.footer-custom { text-align: center; padding: 20px; background-color: #ffffff; border-top: 1px solid #E2E8F0; color: var(--silver-gray); font-size: 0.85rem; margin-top: 30px; }
</style>

<div id="intranet-wrapper">
<div class="header-custom">
<div class="header-content-custom">
<img src="https://raw.githubusercontent.com/mrcimoveis-coder/portal-intranet/main/logo.jpeg" alt="MRC Imóveis">
<span class="portal-title-custom">INTRANET</span>
</div>
</div>

<div class="main-custom">
<div class="dashboard-grid">

<!-- COLUNA 1: SISTEMAS (SANFONA) -->
<details class="topic-column" open>
<summary class="topic-header">
<h2>Sistemas e Aplicativos</h2>
<p>Acesso rápido às ferramentas operacionais.</p>
</summary>
<div class="topic-content">
<a href="https://financeiro-mrc-mrcimoveis.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">💰</span>
<div class="compact-info"><span class="compact-title">Financeiro MRC</span><span class="compact-subtitle">Gestão de receitas e despesas</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://caucoes-mrc-mrcimoveis.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🔐</span>
<div class="compact-info"><span class="compact-title">Gestão de Cauções</span><span class="compact-subtitle">Controle e reajustes de garantias</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://conferencia-boletos-mrc.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📄</span>
<div class="compact-info"><span class="compact-title">Conferência de Boletos</span><span class="compact-subtitle">Validação de dados e arquivos</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://calculo-encerramento-mrc.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🧮</span>
<div class="compact-info"><span class="compact-title">Cálculo de Encerramento</span><span class="compact-subtitle">Conferência de rescisões</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://superlogica.net/clients/?licenca=mrcimob" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🏢</span>
<div class="compact-info"><span class="compact-title">Superlógica Imobiliária</span><span class="compact-subtitle">Acesso ao ERP de gestão</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://carteira-imoveis-mrcimoveis.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📊</span>
<div class="compact-info"><span class="compact-title">Carteira de Imóveis</span><span class="compact-subtitle">Gestão comercial e acervo</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://app-condominios-mrcimoveis.streamlit.app/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🏢</span>
<div class="compact-info"><span class="compact-title">Adm. de Condomínios</span><span class="compact-subtitle">Contatos e senhas vinculadas</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
</div>
</details>

<!-- COLUNA 2: FICHAS CADASTRAIS (SANFONA) -->
<details class="topic-column" open>
<summary class="topic-header">
<h2>Fichas Cadastrais</h2>
<p>Links para envio de cadastros à imobiliária.</p>
</summary>
<div class="topic-content">
<a href="https://pf.163-176-88-73.nip.io/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📝</span>
<div class="compact-info"><span class="compact-title">Ficha Pessoa Física (PF)</span><span class="compact-subtitle">Cadastro de inquilino e fiador</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://pj.163-176-88-73.nip.io/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">💼</span>
<div class="compact-info"><span class="compact-title">Ficha Pessoa Jurídica (PJ)</span><span class="compact-subtitle">Locação para empresas</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
<a href="https://proprietario.163-176-88-73.nip.io/" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🔑</span>
<div class="compact-info"><span class="compact-title">Captação Proprietário</span><span class="compact-subtitle">Disponibilizar novo imóvel</span></div>
</div>
<span class="compact-action">Abrir &rarr;</span>
</a>
</div>
</details>

<!-- COLUNA 3: MANUAIS (SANFONA) -->
<details class="topic-column" open>
<summary class="topic-header">
<h2>Manuais e Procedimentos</h2>
<p>Guias e normas internas para a equipe.</p>
</summary>
<div class="topic-content">
<a href="https://docs.google.com/gview?embedded=1&amp;url=https%3A%2F%2Fraw.githubusercontent.com%2Fmrcimoveis-coder%2Fportal-intranet%2Fmain%2FAluguel_Mensal_Guia_Operacional.pdf" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">🏠</span>
<div class="compact-info"><span class="compact-title">Aluguel Mensal - Guia Operacional</span><span class="compact-subtitle">Cobranças, reajustes, boletos e remessa bancária</span></div>
</div>
<span class="compact-action">Abrir PDF &rarr;</span>
</a>
<a href="https://docs.google.com/document/d/1wW0NCOBAMaFNL32pt55YqfEBCigRRm4LEwi37zMiOBE/preview" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📘</span>
<div class="compact-info"><span class="compact-title">Manual do Superlógica</span><span class="compact-subtitle">Procedimentos e rotinas do sistema</span></div>
</div>
<span class="compact-action">Ler Manual &rarr;</span>
</a>
<a href="https://docs.google.com/document/d/1OVG0TWnb9Wa_Gv-1pyUWD8UU_UotIgTzBC46oKNY5bc/preview" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📋</span>
<div class="compact-info"><span class="compact-title">Procedimentos de Rescisão</span><span class="compact-subtitle">Orientações para desocupação</span></div>
</div>
<span class="compact-action">Ler Procedimento &rarr;</span>
</a>
<a href="https://docs.google.com/document/d/1RCQzuVD8KMgQSKR80Kf5ZY1s4xrsmYhbklDuOONqtCU/preview" target="_blank" class="compact-card">
<div class="compact-card-left">
<span class="compact-icon">📜</span>
<div class="compact-info"><span class="compact-title">Certidões de Venda</span><span class="compact-subtitle">Locais de emissão de CNDs e Ônus Reais</span></div>
</div>
<span class="compact-action">Ler Guia &rarr;</span>
</a>
</div>
</details>

</div>
</div>

<div class="footer-custom">
&copy; Intranet MRC Imóveis — Todos os direitos reservados.
</div>
</div>
"""

html_intranet = render_portal()
st.markdown(html_intranet, unsafe_allow_html=True)
