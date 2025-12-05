from django.db import models


class ChannelType(models.TextChoices):
    WHATSAPP = "WhatsApp", "WhatsApp"
    EMAIL = "E-mail", "E-mail"
    CHAT = "Chat Web", "Chat Web"
    PHONE = "Telefone", "Telefone"
    INSTAGRAM = "Instagram", "Instagram"
    FACEBOOK = "Facebook", "Facebook"
    PINTEREST = "Pinterest", "Pinterest"
    TWITTER = "X (Twitter)", "X (Twitter)"
    THREADS = "Threads", "Threads"
    TELEGRAM = "Telegram", "Telegram"
    WEBHOOK = "Webhook", "Webhook"


class TicketStatus(models.TextChoices):
    OPEN = "Aberto", "Aberto"
    PENDING = "Em andamento", "Em andamento"
    WAITING = "Aguardando cliente", "Aguardando cliente"
    RESOLVED = "Resolvido", "Resolvido"
    CLOSED = "Fechado", "Fechado"


class TaskStatus(models.TextChoices):
    TODO = "A Fazer", "A Fazer"
    IN_PROGRESS = "Em Progresso", "Em Progresso"
    REVIEW = "Em Revisão", "Em Revisão"
    DONE = "Concluído", "Concluído"


class Priority(models.TextChoices):
    LOW = "Baixa", "Baixa"
    MEDIUM = "Média", "Média"
    HIGH = "Alta", "Alta"
    URGENT = "Urgente", "Urgente"


class EventType(models.TextChoices):
    MEETING = "Reunião", "Reunião"
    CALL = "Chamada", "Chamada"
    NOTE = "Nota", "Nota"
    EMAIL = "Email", "Email"


class EventStatus(models.TextChoices):
    SCHEDULED = "scheduled", "scheduled"
    COMPLETED = "completed", "completed"
    CANCELLED = "cancelled", "cancelled"


class NodeType(models.TextChoices):
    TRIGGER = "trigger", "trigger"
    MESSAGE = "message", "message"
    IMAGE = "image", "image"
    VIDEO = "video", "video"
    EMBED = "embed", "embed"
    INPUT_TEXT = "input_text", "input_text"
    INPUT_EMAIL = "input_email", "input_email"
    INPUT_PHONE = "input_phone", "input_phone"
    CONDITION = "condition", "condition"
    WAIT = "wait", "wait"
    EMAIL_SEND = "email_send", "email_send"
    AGENT_HANDOFF = "agent_handoff", "agent_handoff"
    WEBHOOK = "webhook", "webhook"
