# Lista de Tarefas Flet

Aplicativo de lista de tarefas desenvolvido com [Flet](https://flet.dev/) para uso em dispositivos móveis (Android) e desktop.

## Funcionalidades

- Adicionar, editar, excluir e marcar tarefas como concluídas
- Filtrar tarefas por: Todas, Pendentes e Concluídas
- Interface responsiva e adaptada para mobile
- Botão flutuante para adicionar tarefas
- Modal para adicionar nova tarefa
- Armazenamento local (JSON) para desktop  
  > **Atenção:** Para Android/PWA, adapte para usar `flet.storage` ou API web.

## Instalação

1. Clone o repositório:
   ```
   git clone https://github.com/seu-usuario/lista-tarefas-flet.git
   cd lista-tarefas-flet
   ```

2. Instale as dependências:
   ```
   pip install flet
   ```

3. Execute o aplicativo:
   ```
   python main.py
   ```

## Empacotando para Android

1. Instale o Flet App Builder:
   ```
   pip install flet-app-builder
   ```

2. Gere o APK:
   ```
   flet-app-builder build --target android
   ```

> Consulte [Flet App Builder](https://flet.dev/docs/guides/deployment/app-builder/) para detalhes.

## Observações

- O armazenamento local via arquivo JSON funciona apenas no desktop.
- Para Android/PWA, utilize `flet.storage` ou uma API web para persistência dos dados.
- Teste o app em dispositivos reais antes de publicar.

## Licença

Este projeto está sob a licença de HSO SOLUTIONS.