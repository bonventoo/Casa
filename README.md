# Casa - Sistema de Vigilância Computacional Distribuído

Implementação completa em Python com serviços independentes orientados a eventos:

- `camera_service`: ingestão RTSP robusta com reconexão, buffer circular e watchdog.
- `vision_service`: pipeline de visão (detecção + rastreamento + geração de eventos).
- `event_service`: regras de intrusão e loitering com correlação temporal.
- `storage_service`: indexação em SQLite e gravação de clips de evento.
- `api_gateway`: API FastAPI (REST + WebSocket).
- `orchestrator`: inicialização e monitoramento de saúde dos serviços.

## Executar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Para expor a API, rode com `uvicorn` apontando para a app criada em `api_gateway/app.py`.

## Endpoints

- `GET /cameras`
- `GET /events`
- `POST /camera/{id}/snapshot`
- `WS /live/{camera_id}`

## Observações de produção

- Trocar `AsyncEventBus` por Redis Streams/NATS.
- Substituir detector/tracker sintéticos por YOLOv8 + ByteTrack/DeepSORT.
- Ativar JWT + RBAC no API Gateway.
- Isolar câmeras em VLAN e aplicar VPN para acesso administrativo.
