"use client";

import { useState, useRef, useEffect } from "react";
import Image from "next/image";
import { ChatMessage } from "@/types";
import { streamChat } from "@/lib/api-client";
import { generateId } from "@/lib/utils";
import { ChatMessageBubble } from "@/components/chat-message";
import { ChatInput } from "@/components/chat-input";
import { FileUpload } from "@/components/file-upload";
import { ScrollArea } from "@/components/ui/scroll-area";
import { DottedSurface } from "@/components/dotted-surface";
import AnimatedShaderBackground from "@/components/ui/animated-shader-background";

export default function Home() {
  const [messages, setMessages] = useState<ChatMessage[]>(() => {
    if (typeof window === "undefined") return [];
    const saved = sessionStorage.getItem("chat-messages");
    return saved ? JSON.parse(saved) : [];
  });
  const [isStreaming, setIsStreaming] = useState(false);
  const [titleAnimating, setTitleAnimating] = useState(false);
  const [showChat, setShowChat] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  const hasStarted = messages.length > 0;

  // Trigger title slide-up animation and 1s delay before showing chat UI
  useEffect(() => {
    if (hasStarted && !showChat) {
      setTitleAnimating(true);
      const timer = setTimeout(() => {
        setShowChat(true);
        bottomRef.current?.scrollIntoView({ behavior: "smooth" });
      }, 1000);
      return () => clearTimeout(timer);
    }
  }, [hasStarted, showChat]);

  // Persist messages to sessionStorage
  useEffect(() => {
    sessionStorage.setItem("chat-messages", JSON.stringify(messages));
  }, [messages]);

  // Auto-scroll on new messages
  useEffect(() => {
    if (showChat) bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, showChat]);

  const handleSend = (text: string) => {
    const trimmed = text.trim();
    if (!trimmed) return;

    const userMsg: ChatMessage = {
      id: generateId(),
      role: "user",
      content: trimmed,
      timestamp: new Date(),
    };

    const assistantMsg: ChatMessage = {
      id: generateId(),
      role: "assistant",
      content: "",
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMsg, assistantMsg]);
    setIsStreaming(true);

    const history = messages.map((m) => ({ role: m.role, content: m.content }));

    streamChat(
      trimmed,
      history,
      (chunk) => {
        setMessages((prev) => {
          const updated = [...prev];
          const last = updated[updated.length - 1];
          if (last?.role === "assistant") last.content += chunk;
          return updated;
        });
      },
      () => setIsStreaming(false),
      (err) => {
        setMessages((prev) => {
          const updated = [...prev];
          const last = updated[updated.length - 1];
          if (last?.role === "assistant") last.content = `Error: ${err.message}`;
          return updated;
        });
        setIsStreaming(false);
      }
    );
  };

  // 1) Landing UI (before first query) OR transition state (1s delay)
  if (!hasStarted || !showChat) {
    return (
      <div className="relative flex min-h-screen flex-col items-center justify-center text-white px-4">
      <AnimatedShaderBackground />
        <div className="relative z-10 w-full max-w-3xl">
          <div className="mb-8 flex items-center justify-center gap-3">
            
            <h1 className={`text-5xl font-semibold ${titleAnimating ? "animate-slideUpTitle" : "animate-float"}`}>{titleAnimating ? "Chatman" : "Welcome to Chatman"}</h1>
          </div>

          {!titleAnimating && (
            <ChatInput
              onSend={handleSend}
              disabled={isStreaming}
              mode="landing"
              leftSlot={<FileUpload />}
            />
          )}
        </div>
      </div>
    );
  }

  // 2) Chat UI (after first query)
  return (
    <div className="relative min-h-screen bg-transparent text-white">
      <DottedSurface />

      <div className="relative z-10 mx-auto flex h-screen w-full max-w-5xl flex-col px-4">
        {/* removed boxed header bar */}
        <header className="mt-6">
          <h1
            className={`text-center text-4xl font-semibold tracking-tight ${
              titleAnimating ? "animate-slideUpTitle" : ""
            }`}
          >
            Chatman
          </h1>
        </header>

        <ScrollArea className="flex-1 py-4">
          <div className="mx-auto flex w-full max-w-3xl flex-col gap-4 pb-28">
            {messages.map((msg, index) => (
              <ChatMessageBubble
                key={msg.id}
                message={msg}
                isStreaming={
                  isStreaming &&
                  msg.role === "assistant" &&
                  index === messages.length - 1
                }
              />
            ))}
            <div ref={bottomRef} />
          </div>
        </ScrollArea>

        {/* remove extra wrapper border; chatbar style will come from ChatInput */}
        <div className="sticky bottom-0 pb-4">
          <div className="mx-auto w-full max-w-3xl">
            <ChatInput
              onSend={handleSend}
              disabled={isStreaming}
              mode="chat"
              leftSlot={<FileUpload />}
            />
          </div>
        </div>
      </div>
    </div>
  );
}