export interface ChatMessage{
    id: string;
    role: "user" | "assistant";
    content: string;
    timestamp: Date;
}

export interface IngestResponse{
    status: string;
    filename: string;
    pages: number;
    chunks: number;
}

export interface ChatStreamChunk{
    content: string;

}

export interface ChatSyncResponse{
    response: string;
    route: string;
    docs_used: number;
}