# Date Count - Contagem Regressiva

Site simples e bonito que exibe quantos dias faltam para datas especiais:

- 🎂 18 de janeiro - Aniversário do Kael
- 🎄 25 de dezembro - Natal
- 🎂 10 de maio - Aniversário do Paulo
- 🎂 28 de março - Aniversário da Keli

## Rodar com Docker Compose (Portainer)

1. Envie a pasta do projeto para o servidor ou clone via Git no Portainer.
2. No Portainer, vá em **Stacks** → **Add stack**.
3. Escolha **Editor web** ou **Git** e cole o conteúdo do `docker-compose.yml`.
4. Certifique-se de que o arquivo `index.html` esteja no mesmo diretório do `docker-compose.yml`.
5. Implante a stack.

O site ficará disponível na porta `80` do container (ex: `http://seu-ip:80` ou domínio configurado no Portainer).

## Estrutura

```
date_count/
├── index.html
├── Dockerfile
├── docker-compose.yml
└── README.md
```
