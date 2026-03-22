"use client";

import { useState, useRef, useEffect } from "react";
import { ingestPdf } from "@/lib/api-client";
import { Loader2, Paperclip, Check, X } from "lucide-react";
import { cn } from "@/lib/utils";

type FileUploadProps = {
  iconOnly?: boolean;
  className?: string;
};

export function FileUpload({ iconOnly = false, className }: FileUploadProps) {
  const [status, setStatus] = useState<"idle" | "uploading" | "done" | "error">("idle");
  const [info, setInfo] = useState("");
  const [showToast, setShowToast] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  // Auto-dismiss success/error toast after 1.5s and reset to idle
  useEffect(() => {
    if (status === "done" || status === "error") {
      setShowToast(true);
      const timer = setTimeout(() => {
        setShowToast(false);
        setStatus("idle");
        setInfo("");
      }, 1500);
      return () => clearTimeout(timer);
    }
  }, [status]);

  const handleFile = async (file: File) => {
    setStatus("uploading");
    setInfo("");

    try {
      const result = await ingestPdf(file);
      setStatus("done");
      setInfo(`${result.filename} — ${result.pages} pages, ${result.chunks} chunks`);
    } catch (err: any) {
      setStatus("error");
      setInfo(err.message || "Upload failed");
    }
  };

  const openFilePicker = () => {
    inputRef.current?.click();
  };

  return (
    <div className="relative flex items-center gap-3">
      <input
        ref={inputRef}
        type="file"
        accept=".pdf"
        className="hidden"
        onChange={(e) => {
          const file = e.target.files?.[0];
          if (file) handleFile(file);
          e.target.value = "";
        }}
      />

      <button
        type="button"
        disabled={status === "uploading"}
        onClick={openFilePicker}
        className={cn(
          "group inline-flex items-center justify-center transition-colors",
          iconOnly ? "h-8 w-8 rounded-full" : "",
          status === "uploading" && "opacity-70 cursor-not-allowed",
          className
        )}
      >
        <span
          className={cn(
            "clip-hover-circle",
            iconOnly ? "text-zinc-300" : ""
          )}
        >
          {status === "uploading" ? (
            <Loader2 className="h-4 w-4 animate-spin" />
          ) : (
            <Paperclip className="h-4 w-4" />
          )}
        </span>

        {!iconOnly && <>{status === "uploading" ? "Uploading..." : ""}</>}
      </button>

      {/* Success / Error toast overlay */}
      {showToast && (
        <div
          className={cn(
            "absolute -top-12 left-0 flex items-center gap-2 rounded-lg px-3 py-2 text-xs font-medium shadow-lg animate-fadeInOut",
            status === "done"
              ? "bg-green-500/20 text-green-400 border border-green-500/30"
              : "bg-red-500/20 text-red-400 border border-red-500/30"
          )}
        >
          {status === "done" ? (
            <Check className="h-4 w-4 text-green-400 animate-scaleIn" />
          ) : (
            <X className="h-4 w-4 text-red-400 animate-shake" />
          )}
          {status === "done" ? "Uploaded!" : info}
        </div>
      )}
    </div>
  );
}