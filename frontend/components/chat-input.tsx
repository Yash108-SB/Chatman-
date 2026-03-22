"use client";

import { useState, FormEvent, ReactNode } from "react";
import { ArrowUp } from "lucide-react";
import { cn } from "@/lib/utils";

type ChatInputProps = {
  onSend: (text: string) => void;
  disabled?: boolean;
  mode?: "landing" | "chat";
  leftSlot?: ReactNode;
};

export function ChatInput({
  onSend,
  disabled,
  mode = "chat",
  leftSlot,
}: ChatInputProps) {
  const [value, setValue] = useState("");

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (!value.trim() || disabled) return;
    onSend(value);
    setValue("");
  };

  return (
    <form
      onSubmit={handleSubmit}
      className={cn(
        "w-full",
        mode === "chat"
          ? "rounded-2xl border border-white/10 bg-black/55 backdrop-blur-xl shadow-[0_10px_30px_rgba(0,0,0,0.45)]"
          : "rounded-full border border-white/15 bg-black/35 backdrop-blur-md"
      )}
    >
      <div className="flex items-center gap-2 px-3 py-2">
        {leftSlot}

        <input
          value={value}
          onChange={(e) => setValue(e.target.value)}
          disabled={disabled}
          placeholder={mode === "chat" ? "Ask anything" : "How can I help you today?"}
          className={cn(
            "flex-1 bg-transparent text-white placeholder:text-white/55 outline-none",
            mode === "chat" ? "border-0 ring-0 focus:ring-0 focus:outline-none" : ""
          )}
        />

        <button
          type="submit"
          disabled={disabled || !value.trim()}
          className="group/send grid h-10 w-10 place-items-center rounded-full bg-white text-black transition-shadow duration-200 hover:shadow-[0_0_14px_4px_rgba(255,255,255,0.5)] disabled:opacity-50"
        >
          <ArrowUp className="h-4 w-4 arrow-up-anim" />
        </button>
      </div>
    </form>
  );
}