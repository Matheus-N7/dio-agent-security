# Desafio Final — Santander: Cibersegurança do Zero à Prática

A ideia deste projeto é transformar um agente de IA em um mentor voltado para cibersegurança. Em vez de criar um agente do zero, utilizamos como base a estrutura já estabelecida do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

A especialização foi feita por meio da criação de uma nova skill (`vulnerability-analysis`), possibilitando que o DIO Agent atue como um mentor de segurança da informação — ensinando cibersegurança, investigações guiadas e cenários práticos por meio de um processo estruturado: entender o contexto, identificar o risco, explicar a situação e orientar como corrigir e melhorar a segurança.

---

## 1. Ensinando uma Nova Habilidade (`vulnerability-analysis`)

Toda skill deve estar dentro da pasta `skills` do agente, e cada uma representa uma habilidade específica. Na pasta `skills/vulnerability-analysis/`, foram criados:
- `SKILL.md`: contém o processo e as regras de comportamento da skill.
- `README.md`: contém a explicação e o fluxo da skill.

> 📎 *Links:* [SKILL.md](skills/vulnerability-analysis/SKILL.md) | [README.md](skills/vulnerability-analysis/README.md)

---

## 2. Ensinando Fundamentos de Segurança ao DIO Agent

Para adicionar a base de conhecimento em segurança, foi criado o arquivo `security-basics.md` dentro da pasta `agent/knowledge/`.

Ele funciona como referência para que, sempre que o estudante perguntar sobre conceitos de segurança (vulnerabilidade, ameaça, risco, tríade CID e boas práticas), o agente consulte esse documento e responda de forma consistente.

> 📎 *Link:* [security-basics.md](agent/knowledge/security-basics.md)

---

## 3. Atualizando a Persona do Agente

O DIO Agent atua como mentor de estudos e tecnologia. A atualização preserva sua personalidade original e adiciona o foco em segurança defensiva.

Para isso, foi adicionado o seguinte trecho no arquivo `agent/persona.md`:

> *"Ele também atua como mentor de cibersegurança e AppSec, ensinando boas práticas defensivas e análise de riscos."*

> 📎 *Link:* [persona.md](agent/persona.md)

---

## 4. Atualizando o Arquivo `AGENTS.md`

Para que o agente saiba quando acionar a nova skill, ela foi registrada na tabela de skills do arquivo `AGENTS.md`:

```markdown
| Análise de vulnerabilidades | quer analisar vulnerabilidades, CVEs, riscos de segurança ou falhas em código/servidores | `skills/vulnerability-analysis/SKILL.md` |
```

> 📎 *Link:* [AGENTS.md](AGENTS.md)

---

## 5. Teste Prático com Código Vulnerável (`app.py`)

O arquivo `app.py` apresenta uma vulnerabilidade crítica que pode ser explorada com **SQL Injection**. O código cria uma função de login que recebe usuário e senha e monta uma consulta no banco de dados usando concatenação direta (`f-string`), decidindo se libera ou não o acesso.

> 📎 *Links:* [app.py](evidencias/app.py) | [test_loginSQL](evidencias/test_loginSQL.png)

### Revisão de código com o agente

**Prompt enviado ao agente:**
> *"Atue como um Especialista em AppSec. Leia o arquivo `app.py` nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la. Cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura."*

> 📎 *Respostas do agente:* [resposta1](evidencias/resposta1.png) | [resposta2](evidencias/resposta2.png) | [resposta3](evidencias/resposta3.png) | [resposta4](evidencias/resposta4.png)

### Verificação após a correção do código

**Prompt enviado ao agente:**
> *"O arquivo `app.py` foi atualizado. Faça uma nova varredura e me confirme se a vulnerabilidade de SQL Injection foi mitigada."*

> 📎 *Evidências:* [Resposta 5](evidencias/resposta5.png) | [appcorrigido.py](evidencias/appcorrigido.py) | [CloginSQL](evidencias/CloginSQL.png)

---

## Conclusão e Agradecimentos

Com a utilização das skills, não estamos usando o agente apenas como um explicador, mas como uma ferramenta de revisão de segurança.

Neste cenário, o agente recebeu um código vulnerável e conduziu o estudante pelo mesmo raciocínio que um profissional de segurança utiliza: identificar a vulnerabilidade, entender o motivo dela, aplicar uma correção segura e validar o resultado.

**Agradecimentos:** À **DIO** e ao **Santander** pela oportunidade de aprender sobre cibersegurança na prática! 🚀🛡️

---

## 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

O Harness utilizado nesse projeto foi o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/Matheus-N7/dio-agent-security.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Ensina estudantes a analisar vulnerabilidades de forma defensiva, didática e profissional. | " Esse código possui alguma vulnerabilidade?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
