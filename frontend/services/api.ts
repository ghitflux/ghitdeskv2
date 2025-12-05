import { Ticket, Task, Contact, CalendarEvent, FlowNode, FlowConnection, User } from '../types';

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';
const TENANT_HEADER = import.meta.env.VITE_TENANT || localStorage.getItem('ghitdesk_tenant') || '';
const AUTH_TOKEN = () => localStorage.getItem('ghitdesk_token');

type RequestOptions = RequestInit & { skipAuth?: boolean };

const buildHeaders = (options?: RequestOptions): HeadersInit => {
    const headers: Record<string, string> = {
        'Content-Type': 'application/json',
    };
    const token = options?.skipAuth ? null : AUTH_TOKEN();
    if (token) headers.Authorization = `Bearer ${token}`;
    if (TENANT_HEADER) headers['X-Tenant'] = TENANT_HEADER;
    return { ...headers, ...(options?.headers || {}) };
};

async function request<T>(path: string, options?: RequestOptions): Promise<T> {
    const res = await fetch(`${API_BASE}${path}`, {
        ...options,
        headers: buildHeaders(options),
    });

    if (!res.ok) {
        const errorText = await res.text();
        throw new Error(errorText || `Request to ${path} failed`);
    }
    if (res.status === 204) {
        return null as T;
    }
    return res.json();
}

const mapUser = (u: any): User => ({
    id: String(u?.id ?? u?.username ?? ''),
    name: `${u?.first_name ?? ''} ${u?.last_name ?? ''}`.trim() || u?.username || u?.email || 'Usuário',
    avatar: u?.avatar || '',
    role: (u?.role as User['role']) || 'agent',
    email: u?.email,
});

const mapContactAsUser = (c: any): User => ({
    id: String(c?.id ?? ''),
    name: c?.name || 'Cliente',
    avatar: c?.avatar || '',
    role: 'customer',
    email: c?.email,
});

const mapMessage = (m: any) => ({
    id: String(m.id),
    senderId: String(m.sender_user ?? m.sender_contact ?? ''),
    content: m.content,
    timestamp: m.timestamp,
    isInternal: m.is_internal,
    attachments: m.attachments || [],
});

const mapTicket = (t: any): Ticket => ({
    id: String(t.id),
    subject: t.subject,
    description: t.description,
    channel: t.channel,
    status: t.status,
    priority: t.priority,
    lastMessageAt: t.last_message_at,
    unreadCount: t.unread_count ?? 0,
    tags: t.tags || [],
    slaStatus: t.sla_status,
    customer: t.customer ? mapContactAsUser(t.customer) : { id: 'customer', name: 'Cliente', avatar: '', role: 'customer' },
    assignee: t.assignee ? mapUser(t.assignee) : undefined,
    messages: (t.messages || []).map(mapMessage),
});

const mapTask = (t: any): Task => ({
    id: String(t.id),
    title: t.title,
    description: t.description,
    status: t.status,
    priority: t.priority,
    tags: t.tags || [],
    assignees: (t.assignees || []).map(mapUser),
    progress: t.progress ?? 0,
    checklist: t.checklist || { total: 0, completed: 0 },
    comments: t.comments_count ?? 0,
    attachments: t.attachments_count ?? 0,
    dueDate: t.due_date,
    project: t.project,
    subtasks: (t.subtasks || []).map((st: any) => ({ id: String(st.id), title: st.title, completed: st.completed })),
});

const mapContact = (c: any): Contact => ({
    id: String(c.id),
    name: c.name,
    email: c.email,
    phone: c.phone,
    avatar: c.avatar,
    document: c.document,
    primaryChannel: c.primary_channel,
    lastInteraction: c.last_interaction,
    tags: c.tags || [],
    rating: Number(c.rating ?? 0),
    company: c.company,
});

const mapEvent = (e: any): CalendarEvent => ({
    id: String(e.id),
    title: e.title,
    description: e.description,
    start: e.start_time,
    end: e.end_time,
    type: e.type,
    attendees: (e.participants || []).map(mapUser),
    status: e.status,
    relatedTicketId: e.related_ticket,
});

const mapFlowNode = (n: any): FlowNode => ({
    id: String(n.id),
    type: n.type,
    x: n.position_x ?? n.x ?? 0,
    y: n.position_y ?? n.y ?? 0,
    data: {
        title: n.data?.title ?? n.config?.title ?? '',
        description: n.data?.description ?? n.config?.description,
        iconName: n.data?.iconName ?? n.config?.iconName,
        content: n.data?.content ?? n.config?.content,
        url: n.data?.url ?? n.config?.url,
        variable: n.data?.variable ?? n.config?.variable,
        placeholder: n.data?.placeholder ?? n.config?.placeholder,
        options: n.data?.options ?? n.config?.options,
        subject: n.data?.subject ?? n.config?.subject,
        to: n.data?.to ?? n.config?.to,
        condition: n.data?.condition ?? n.config?.condition,
        duration: n.data?.duration ?? n.config?.duration,
    },
});

const mapFlowConnection = (c: any): FlowConnection => ({
    id: String(c.id),
    from: String(c.from_node ?? c.from ?? ''),
    to: String(c.to_node ?? c.to ?? ''),
});

const serializeTicket = (ticket: Partial<Ticket>) => ({
    subject: ticket.subject,
    description: ticket.description,
    status: ticket.status,
    priority: ticket.priority,
    channel: ticket.channel,
    tags: ticket.tags,
    unread_count: ticket.unreadCount,
    sla_status: ticket.slaStatus,
    customer_id: ticket.customer?.id,
    assignee_id: ticket.assignee?.id,
});

const serializeTask = (task: Partial<Task>) => ({
    title: task.title,
    description: task.description,
    status: task.status,
    priority: task.priority,
    tags: task.tags,
    due_date: task.dueDate,
    project: task.project,
    attachments_count: task.attachments,
    comments_count: task.comments,
    assignee_ids: task.assignees?.map(a => a.id),
    subtasks: task.subtasks?.map(st => ({ id: st.id, title: st.title, completed: st.completed })),
});

const serializeContact = (contact: Partial<Contact>) => ({
    name: contact.name,
    email: contact.email,
    phone: contact.phone,
    avatar: contact.avatar,
    document: contact.document,
    primary_channel: contact.primaryChannel,
    last_interaction: contact.lastInteraction,
    tags: contact.tags,
    rating: contact.rating,
    company: contact.company,
});

const serializeEvent = (event: Partial<CalendarEvent>) => ({
    title: event.title,
    description: event.description,
    start_time: event.start,
    end_time: event.end,
    type: event.type,
    status: event.status,
    related_ticket: event.relatedTicketId,
    participant_ids: event.attendees?.map(a => a.id),
});

export const api = {
    getTickets: async (): Promise<Ticket[]> => {
        const res = await request<any[]>('/tickets/');
        return res.map(mapTicket);
    },
    createTicket: async (data: Partial<Ticket>): Promise<Ticket> => {
        const res = await request<any>('/tickets/', { method: 'POST', body: JSON.stringify(serializeTicket(data)) });
        return mapTicket(res);
    },
    updateTicket: async (id: string, data: Partial<Ticket>): Promise<Ticket> => {
        const res = await request<any>(`/tickets/${id}/`, { method: 'PATCH', body: JSON.stringify(serializeTicket(data)) });
        return mapTicket(res);
    },
    deleteTicket: async (id: string): Promise<void> => {
        await request(`/tickets/${id}/`, { method: 'DELETE' });
    },
    getTasks: async (): Promise<Task[]> => {
        const res = await request<any[]>('/tasks/');
        return res.map(mapTask);
    },
    createTask: async (data: Partial<Task>): Promise<Task> => {
        const res = await request<any>('/tasks/', { method: 'POST', body: JSON.stringify(serializeTask(data)) });
        return mapTask(res);
    },
    updateTask: async (id: string, data: Partial<Task>): Promise<Task> => {
        const res = await request<any>(`/tasks/${id}/`, { method: 'PATCH', body: JSON.stringify(serializeTask(data)) });
        return mapTask(res);
    },
    deleteTask: async (id: string): Promise<void> => {
        await request(`/tasks/${id}/`, { method: 'DELETE' });
    },
    getContacts: async (): Promise<Contact[]> => {
        const res = await request<any[]>('/contacts/');
        return res.map(mapContact);
    },
    createContact: async (data: Partial<Contact>): Promise<Contact> => {
        const res = await request<any>('/contacts/', { method: 'POST', body: JSON.stringify(serializeContact(data)) });
        return mapContact(res);
    },
    updateContact: async (id: string, data: Partial<Contact>): Promise<Contact> => {
        const res = await request<any>(`/contacts/${id}/`, { method: 'PATCH', body: JSON.stringify(serializeContact(data)) });
        return mapContact(res);
    },
    deleteContact: async (id: string): Promise<void> => {
        await request(`/contacts/${id}/`, { method: 'DELETE' });
    },
    getEvents: async (): Promise<CalendarEvent[]> => {
        const res = await request<any[]>('/events/');
        return res.map(mapEvent);
    },
    createEvent: async (data: Partial<CalendarEvent>): Promise<CalendarEvent> => {
        const res = await request<any>('/events/', { method: 'POST', body: JSON.stringify(serializeEvent(data)) });
        return mapEvent(res);
    },
    updateEvent: async (id: string, data: Partial<CalendarEvent>): Promise<CalendarEvent> => {
        const res = await request<any>(`/events/${id}/`, { method: 'PATCH', body: JSON.stringify(serializeEvent(data)) });
        return mapEvent(res);
    },
    deleteEvent: async (id: string): Promise<void> => {
        await request(`/events/${id}/`, { method: 'DELETE' });
    },
    getFlowNodes: async (): Promise<FlowNode[]> => {
        const res = await request<any[]>('/automations/nodes/');
        return res.map(mapFlowNode);
    },
    getFlowConnections: async (): Promise<FlowConnection[]> => {
        const res = await request<any[]>('/automations/connections/');
        return res.map(mapFlowConnection);
    },
    createFlowNode: async (flowId: string, node: Partial<FlowNode>): Promise<FlowNode> => {
        const res = await request<any>('/automations/nodes/', {
            method: 'POST',
            body: JSON.stringify({
                flow: flowId,
                type: node.type,
                label: node.data?.title,
                data: node.data,
                position_x: node.x,
                position_y: node.y,
            }),
        });
        return mapFlowNode(res);
    },
    updateFlowNode: async (id: string, node: Partial<FlowNode>): Promise<FlowNode> => {
        const res = await request<any>(`/automations/nodes/${id}/`, {
            method: 'PATCH',
            body: JSON.stringify({
                type: node.type,
                label: node.data?.title,
                data: node.data,
                position_x: node.x,
                position_y: node.y,
            }),
        });
        return mapFlowNode(res);
    },
    deleteFlowNode: async (id: string): Promise<void> => {
        await request(`/automations/nodes/${id}/`, { method: 'DELETE' });
    },
    createFlowConnection: async (flowId: string, connection: Partial<FlowConnection>): Promise<FlowConnection> => {
        const res = await request<any>('/automations/connections/', {
            method: 'POST',
            body: JSON.stringify({
                flow: flowId,
                from_node: connection.from,
                to_node: connection.to,
                label: (connection as any).label,
            }),
        });
        return mapFlowConnection(res);
    },
    deleteFlowConnection: async (id: string): Promise<void> => {
        await request(`/automations/connections/${id}/`, { method: 'DELETE' });
    },
    getMetrics: async () => {
        return request('/tickets/metrics/summary/');
    },
};

export default api;
