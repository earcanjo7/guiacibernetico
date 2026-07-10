# Analise GPT - Carrossel Boleto Falso

Data da analise: 7 de julho de 2026.

Arquivos analisados:

- `1.contexto.md`
- `Pesquisa-ver1.md`
- `prompt-carrossel.txt`
- `carrossel-boleto-falso.md`
- `gerar_carrossel.py`
- `gc_common.py`
- `logo_rgba.png`
- `Guia_Cibernetico_Analise_Carrossel_Boleto_Falso.pdf`
- `slide1.png` a `slide8.png`
- `slide1-ver2.png` a `slide8-ver2.png`

## Resumo executivo

A versao 2 feita pela Meta IA melhora a comunicacao visual e reduz a carga cognitiva dos slides. Os ganhos mais claros estao na simplificacao dos textos, na hierarquia visual mais forte, no agrupamento dos sinais de alerta e na reorganizacao da resposta pos-golpe.

Contudo, a versao 2 nao deve ser publicada como esta. Ha tres problemas principais:

1. A logo usada nao e a logo oficial do Guia Cibernetico.
2. O dado "R$ 10 bi" atribuido a FEBRABAN nao esta documentado nos arquivos locais de pesquisa e precisa de fonte verificavel antes de entrar no material.
3. Alguns textos da versao 2 ganharam impacto, mas perderam precisao ou neutralidade, especialmente "Anuncio falso no Google", uso de banco real no boleto ilustrativo e a ausencia de ressalva clara de que os numeros do slide 2 nao sao especificos de boleto falso.

Recomendacao: usar a versao 2 como referencia de layout e reducao textual, mas corrigir marca, fontes, ressalvas e alguns termos antes da versao final.

## Parecer da Meta IA

O PDF apresenta uma analise consistente sobre os pontos fortes do carrossel original:

- narrativa em funil;
- tom familiar e protetivo;
- uso de fontes de autoridade;
- identidade escura com azul ciano;
- foco em prevencao, identificacao e resposta.

Tambem sao pertinentes as criticas:

- excesso de texto nos slides 5, 6 e 7;
- necessidade de explicar DDA;
- necessidade de destacar melhor o ponto alterado no boleto;
- prioridade de preservar provas no pos-golpe;
- importancia de testar legibilidade em tela pequena.

O principal ponto fraco do parecer e tratar a troca de "R$ 99 bi" por "R$ 10 bi" como uma correcao consolidada, sem incluir no proprio diretorio uma fonte direta que sustente esse numero e seu enquadramento.

## Analise da versao 2

### Identidade visual e marca

A versao 2 melhorou a presenca visual: os slides estao mais fortes, com tipografia grande, contraste alto e melhor leitura em celular.

Mas a identidade de marca foi comprometida. O arquivo oficial `logo_rgba.png` tem um escudo dentro de um quadrado arredondado com circuito ao fundo. A versao 2 usa uma logo de escudo/circuito diferente no cabecalho e um segundo icone simplificado no rodape. Isso cria inconsistencia de marca e passa a impressao de material gerado fora do sistema visual do Guia.

Correcao necessaria:

- substituir todas as logos da versao 2 por `logo_rgba.png`;
- usar a mesma marca no cabecalho, rodape e slide final;
- evitar icones alternativos de escudo como substitutos da logo;
- padronizar o tamanho e a posicao da marca em todos os slides.

### Formato e exportacao

Os slides originais estao em 1080 x 1350. Os `ver2` estao em 1408 x 1760. Ambos mantem proporcao 4:5, adequada para Instagram, mas a mudanca de resolucao indica que a versao 2 foi gerada por outro fluxo.

Recomendacao:

- definir um padrao unico de exportacao para o projeto;
- se o fluxo principal for `gerar_carrossel.py`, manter 1080 x 1350;
- se preferir maior resolucao, atualizar o gerador para exportar todos os slides no novo tamanho, sem misturar versoes.

### Slide 1

Melhoria da Meta IA:

- A frase "Golpe do boleto falso. Parece real. O dinheiro vai para outra pessoa." e mais direta e tem melhor gancho.
- O boleto grande com lupa comunica rapidamente onde esta o risco.

Problemas:

- A logo nao e oficial.
- O boleto usa visual muito realista e menciona "Banco do Brasil", codigo "001-9", beneficiario e dados pessoais ficticios. Isso pode parecer exemplo real ou associar indevidamente a marca de um banco ao golpe.

Recomendacao:

- manter o gancho mais direto;
- trocar a logo pela oficial;
- usar banco ficticio, como "BANCO EXEMPLO";
- manter CPF e dados sempre mascarados;
- evitar banco real salvo se houver motivo editorial claro e fonte.

### Slide 2

Melhorias:

- Numeros maiores e mais legiveis.
- Cards mais fortes e escaneaveis.
- Reducao do texto introdutorio.

Problemas:

- O slide 2 da versao 2 inclui "R$ 10 bi prejuizo dos bancos com golpes em 2024". Esse dado nao consta em `Pesquisa-ver1.md`, `prompt-carrossel.txt` nem `carrossel-boleto-falso.md`.
- A versao anterior fazia uma ressalva clara: dados gerais sobre golpes digitais/financeiros, nao exclusivos de boleto falso. A versao 2 enfraquece essa ressalva.
- "Prejuizo dos bancos" nao e o mesmo recorte de "perdas no pais" ou "vitimas de boleto falso". O dado pode ser valido, mas precisa ser enquadrado com precisao.

Recomendacao:

- nao publicar o dado "R$ 10 bi" sem link direto da FEBRABAN ou fonte primaria/secundaria confiavel;
- se o dado for mantido, escrever algo como: "prejuizo estimado dos bancos com fraudes em 2024", apenas se a fonte confirmar exatamente esse recorte;
- incluir rodape claro: "dados gerais sobre golpes/fraudes, nao exclusivos de boleto falso";
- se a fonte nao for encontrada, manter os dados GASA ja documentados: 70%, 252 tentativas e R$ 99 bi, com a ressalva de que sao dados gerais.

### Slide 3

Melhorias:

- Layout mais visual e simples.
- Icones maiores e melhor compreensao dos caminhos de chegada.
- Boa reducao de texto.

Problemas:

- "Anuncio falso no Google" usa uma marca especifica. O roteiro original dizia "busca online", que e mais neutro e mais abrangente.
- O slide ficou bom para leigos, mas a seta/fluxo pode sugerir que so ha dois caminhos principais, enquanto o texto lista tres.

Recomendacao:

- trocar "Anuncio falso no Google" por "Anuncio falso em busca online";
- manter os icones grandes;
- preservar a linguagem simples.

### Slide 4

Melhorias:

- A remocao dos percentuais de ligacao/SMS/e-mail foi positiva. Aqueles dados eram gerais e poderiam confundir.
- O destaque vermelho no codigo de barras ficou mais claro.
- O slide comunica melhor a ideia de que o boleto pode parecer normal.

Problemas:

- O uso de "Banco do Brasil" e codigo "001-9" deve ser evitado em um exemplo ficticio.
- O slide fala "linha digitavel ou codigo de barras alterados", mas visualmente destaca mais o codigo de barras do que a linha digitavel.
- O texto "Atendimento falso se passando por banco, empresa ou escola" ficou mais curto, mas perdeu exemplos relevantes do roteiro, como condominio, plano de saude e concessionaria. Nao precisa listar todos, mas o recorte ficou um pouco estreito.

Recomendacao:

- trocar o nome do banco por "BANCO EXEMPLO";
- destacar tambem a linha digitavel ou ajustar o texto para "codigo de barras ou linha digitavel";
- considerar "empresa, banco ou prestador de servico" para abranger mais casos sem alongar.

### Slide 5

Melhorias:

- Excelente agrupamento em tres blocos: dados que nao batem, pressao para pagar e canal suspeito.
- Muito melhor para memorizacao do que uma lista corrida.
- A caixa branca aumenta leitura e contraste.

Problemas:

- A caixa branca destoa um pouco da identidade navy/cyan do Guia. Funciona para legibilidade, mas parece menos integrada ao sistema visual original.
- "Desconto que nao existe" e mais coloquial, mas pode ser impreciso. Em alguns golpes o desconto existe como promessa falsa; melhor dizer "desconto incomum" ou "desconto bom demais".
- "Site parecido" poderia ser mais especifico: "dominio parecido com o oficial".

Recomendacao:

- manter a estrutura em tres blocos;
- ajustar textos para:
  - "Beneficiario diferente no app do banco";
  - "CNPJ, valor ou vencimento nao batem";
  - "\"Pague hoje\", \"ultima chance\", \"evite protesto\"";
  - "Desconto incomum";
  - "Link encurtado ou dominio parecido";
  - "Boleto enviado por canal nao solicitado".

### Slide 6

Melhorias:

- Forte reducao do checklist para tres passos.
- Explicacao do DDA no rodape e uma boa melhoria.
- "Abra o app do banco e veja o nome do beneficiario" e mais concreto do que "confira o beneficiario".

Problemas:

- A versao 2 remove verificacoes importantes: CNPJ/CPF, valor, vencimento e banco emissor.
- "Confirme por telefone oficial" e bom, mas deveria ser "canal oficial" para incluir site/app, area logada e atendimento validado.
- O rodape "DDA = boletos registrados no seu CPF no banco" ajuda, mas pode simplificar demais. DDA tambem pode envolver CNPJ e depende de habilitacao no banco.

Recomendacao:

- manter a estrutura de tres passos, mas recuperar um item de comparacao:
  1. "Gere o boleto no site ou app oficial."
  2. "No app do banco, confira beneficiario, CNPJ, valor e vencimento."
  3. "Na duvida, pare e confirme por canal oficial."
- rodape: "DDA: area do banco para ver boletos registrados no seu CPF/CNPJ."

### Slide 7

Melhorias:

- Excelente inversao de prioridade: "Nao apague nada. Tire prints" deve vir primeiro.
- A ordem fica mais pratica para quem acabou de cair ou suspeita do golpe.
- O slide esta legivel e direto.

Problemas:

- "Avise a empresa real" e compreensivel, mas informal. Melhor "contate a empresa que deveria receber".
- Faltou "reuna comprovantes, mensagens e boleto recebido" ou esse conteudo ficou condensado demais em "tire prints".

Recomendacao:

- manter a ordem da versao 2;
- ajustar para:
  1. "Nao apague nada. Tire prints."
  2. "Fale agora com seu banco."
  3. "Contate a empresa que deveria receber."
  4. "Registre boletim de ocorrencia."
- se houver espaco, incluir microtexto: "guarde comprovante, boleto e mensagens".

### Slide 8

Melhorias:

- CTA visualmente mais forte.
- "Ensine isso para sua familia" esta alinhado ao tom protetivo do Guia.
- Fontes aparecem no slide, o que melhora autonomia fora da legenda.

Problemas:

- A logo no slide final tambem nao e oficial.
- O botao grande ocupa muito espaco e compete com a mensagem principal.
- "Fontes: GASA 2025, Canaltech e FEBRABAN" ainda depende da validacao do dado FEBRABAN usado no slide 2.

Recomendacao:

- trocar a logo pela oficial;
- manter o CTA, mas reduzir um pouco a altura do botao;
- manter fontes no slide final, mas alinhar exatamente as fontes usadas no conteudo publicado.

## Analise de conteudo e fontes

Os arquivos locais sustentam com seguranca:

- 70% dos brasileiros foram vitimas de golpe nos ultimos 12 meses, segundo GASA Brazil;
- 252 tentativas/encontros de golpe por brasileiro por ano, segundo GASA Brazil;
- R$ 99 bilhoes em perdas estimadas com golpes no Brasil, segundo GASA Brazil;
- percentuais de canais de inicio de golpe conforme materia do Canaltech baseada no relatorio da GASA;
- recomendacao de uso do DDA com base na FEBRABAN.

O dado "R$ 10 bi prejuizo dos bancos com golpes em 2024" aparece no PDF da Meta IA, mas nao aparece nos arquivos de pesquisa do diretorio. Por isso, nao deve substituir automaticamente o dado de R$ 99 bi.

Ponto importante: mesmo que o dado de R$ 10 bi seja confirmado, ele mede outro fenomeno. "Prejuizo dos bancos" nao e igual a "perdas estimadas com golpes no Brasil" e tambem nao e igual a "prejuizo com boleto falso". Misturar esses recortes pode reduzir a credibilidade do Guia.

## Recomendacao final de versao

Melhor caminho: criar uma versao 3 combinando:

- estrutura visual e concisao da versao 2;
- logo oficial e sistema visual do `gerar_carrossel.py`;
- estatisticas ja documentadas em `Pesquisa-ver1.md`, ou novo dado FEBRABAN somente com fonte direta;
- ressalva explicita de que os dados gerais nao sao exclusivos de boleto falso;
- exemplos ficticios sem banco real;
- copy mais direta, mas sem perder precisao.

## Prioridade de correcoes

Alta prioridade:

1. Substituir todas as logos da versao 2 por `logo_rgba.png`.
2. Validar ou remover o dado "R$ 10 bi".
3. Reintroduzir a ressalva "dados gerais, nao exclusivos de boleto falso" no slide 2.
4. Trocar "Banco do Brasil" por banco ficticio.

Media prioridade:

1. Trocar "Anuncio falso no Google" por "Anuncio falso em busca online".
2. Ajustar o slide 6 para recuperar a conferencia de CNPJ, valor e vencimento.
3. Trocar "Avise a empresa real" por "Contate a empresa que deveria receber".
4. Revisar o uso das caixas brancas para ficarem mais integradas ao visual do Guia.

Baixa prioridade:

1. Padronizar resolucao entre as versoes.
2. Ajustar espacos e tamanhos de CTA no slide 8.
3. Criar uma legenda atualizada que reflita exatamente a versao final dos slides.

## Veredito

A Meta IA trouxe melhorias reais de comunicacao. A versao 2 e mais forte visualmente e mais adequada para leitura rapida em celular. Entretanto, ela nao esta pronta para publicacao porque quebra a identidade oficial da marca e introduz um dado estatistico ainda nao comprovado pelos arquivos locais.

Minha recomendacao e nao descartar a versao 2. Ela deve servir como direcao para uma versao final, mas com governanca editorial: marca oficial, fontes verificadas, exemplos ficticios e linguagem precisa.
