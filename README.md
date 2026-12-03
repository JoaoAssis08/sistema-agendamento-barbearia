# Sistema de Agendamento — Barbearia

Sistema de agendamento para barbearia desenvolvido do zero em **Python (POO)**, com regras de conflito de horários e faturamento — evoluindo para uma aplicação **Full-Stack** (FastAPI, PostgreSQL e React).

> **Status:** 🚧 Em desenvolvimento — **v1 (Python POO / CLI)**

---

## 🎯 Objetivo do Projeto

Construir uma aplicação real de ponta a ponta, partindo da modelagem orientada a objetos e evoluindo gradualmente até uma API REST com banco de dados relacional, interface web e deploy em produção.

---

## 📋 Regras de Negócio (v1)

- **Agenda única:** controle de 1 barbeiro na v1 *(múltiplos profissionais planejados para a v2)*.
- **Clientes:** cadastro obrigatório com nome e telefone.
- **Serviços:** cada serviço possui nome, preço (`> 0`) e duração em minutos (`> 0`). Cada agendamento vincula 1 serviço *(combos como "Corte + Barba" são cadastrados como um serviço próprio)*.
- **Horário comercial:** atendimentos das **09h00 às 19h00**, devendo iniciar e **terminar** dentro desse intervalo.
- **Sem datas no passado:** não é permitido criar agendamentos para horários anteriores ao momento atual.
- **Bloqueio de conflitos:** impede sobreposição de horários considerando o intervalo `[início, fim)` calculado pela duração do serviço.
- **Status e faturamento:** todo agendamento nasce como `agendado` e pode passar para `concluido` ou `cancelado`.
  - Agendamentos `cancelado` liberam o horário automaticamente e não entram no faturamento.
  - Um agendamento cancelado não pode ser concluído (e vice-versa).
  - O faturamento contabiliza apenas agendamentos `concluido`.

---

## ⚙️ Funcionalidades Planejadas (v1)

- [ ] Cadastro e listagem de clientes
- [ ] Cadastro e listagem de serviços
- [ ] Criação, listagem e cancelamento de agendamentos
- [ ] Validação de horário comercial e bloqueio de choque de horários
- [ ] Relatório simples de faturamento
- [ ] Persistência dos dados em JSON

---

## 🛠️ Tecnologias

- **Atual (v1):** Python 3 (POO, `datetime`, JSON)
- **Próximas fases:** FastAPI, PostgreSQL, SQLAlchemy, Pytest, React, TypeScript, Docker

---

## 🗺️ Roadmap de Evolução

- [ ] **v1 — Python POO (CLI):** modelagem de domínio, regras de negócio e persistência em JSON
- [ ] **v2 — API REST:** back-end com FastAPI + PostgreSQL + autenticação JWT + testes automatizados
- [ ] **v3 — Front-end:** painel interativo com React + TypeScript
- [ ] **v4 — Produção:** containerização com Docker, CI no GitHub Actions e deploy no ar

---

## 🚀 Como executar localmente

*(Em breve — assim que a v1 estiver executável pelo terminal, os comandos de instalação e uso estarão aqui.)*

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](./LICENSE) para mais detalhes.