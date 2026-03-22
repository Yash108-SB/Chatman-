import { ChatMessage } from "@/types";
import { cn } from "@/lib/utils";

interface Props {
  message: ChatMessage;
  isStreaming?: boolean;
}

function WaveDots() {
  return (
    <span className="inline-flex items-center gap-[3px] ml-2">
      {[0, 1, 2].map((i) => (
        <span
          key={i}
          className="inline-block h-[6px] w-[6px] rounded-full bg-zinc-300"
          style={{
            animation: "waveBounce 1.2s ease-in-out infinite",
            animationDelay: `${i * 0.15}s`,
          }}
        />
      ))}
    </span>
  );
}

export function ChatMessageBubble({ message, isStreaming }: Props) {
  const isUser = message.role === "user";

  return (
    <div className={cn("flex w-full", isUser ? "justify-end" : "justify-start")}>
      <div
        className={cn(
          "max-w-[75%] rounded-2xl px-4 py-3 text-sm whitespace-pre-wrap",
          isUser
            ? "bg-blue-600 text-white rounded-br-sm"
            : "bg-zinc-800 text-zinc-100 rounded-bl-sm"
        )}
      >
                {/* Label above content */}
        <p className={cn(
          "text-[10px] font-semibold mb-1 uppercase tracking-wider",
          isUser ? "text-blue-200" : "text-zinc-400"
        )}>
          {isUser ? "You" : "AI"}
        </p>

        {message.content}
        {!isUser && isStreaming && <WaveDots />}
      </div>
    </div>
  );
}