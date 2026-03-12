import React, { useState, useEffect, useRef } from 'react';

import ChartRenderer from "../components/ChartRender";

import {
  MessageSquare,
  Plus,
  SendHorizontal,
  User,
  Bot,
  PanelLeft,
  Settings,
  ChevronDown
} from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

import {
  createConversation,
  submitQuery,
  loadConversation,
  getUserConversations
} from '@/services/chatService';

import {
  logout
}from '@/services/authService';


import api from '@/config/api';

type Message = {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
};

type ChartResponse = {
  format: "pie" | "bar";
  data: any[];
};

type SettingsMenuProps = {
  onClose: () => void;
};
export default function ChatGPTUI() {

  const [conversations, setConversations] = useState<any[]>([]);
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [isSidebarOpen, setIsSidebarOpen] = useState(true);
  const scrollRef = useRef<HTMLDivElement>(null);
  const initialized = useRef(false);
  const [isLoading, setIsLoading] = useState(false);
  const [open, setOpen] = useState(false);
  const menuRef = useRef<HTMLDivElement>(null);
  const [response, setResponse] = useState<ResponseType | null>(null);

  // Auto scroll
  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  useEffect(() => {
  const handleClickOutside = (e: MouseEvent) => {
    if (menuRef.current && !menuRef.current.contains(e.target as Node)) {
      setOpen(false);
    }
  };

  window.addEventListener("click", handleClickOutside);
  return () => window.removeEventListener("click", handleClickOutside);
}, []);

  const openConversation = async (id: string) => {
    setConversationId(id);

    const res = await loadConversation(id);

      const msgs = Array.isArray(res) ? res : res.messages || [];

      setMessages(
        msgs.map((m: any) => ({
          id: m.id,
          role: m.role,
          content: m.content,
          timestamp: new Date(m.created_at),
        }))
      );
  };


   useEffect(() => {

      if (initialized.current) return;
          initialized.current = true;

      const init = async () => {

              let chats = await getUserConversations();

              if (chats.length === 0) {
                const conv = await createConversation();
                chats = [conv];
              }

              setConversations(chats);

              if (chats.length > 0) {
                setConversationId(chats[0].id);
                openConversation(chats[0].id);
              }
      };
      init();

  }, []);

  
  const handleNewChat = async () => {
    const conv = await createConversation();

    setConversationId(conv.id);
    setMessages([]);

    setConversations(prev => [conv, ...prev]);
  };

  const handleSend = async () => {
  if (!input.trim() || !conversationId) return;

  const userText = input;

  const newUserMessage: Message = {
    id: Date.now().toString(),
    role: "user",
    content: userText,
    timestamp: new Date(),
  };

  setMessages(prev => [...prev, newUserMessage]);
  setInput("");

  setIsLoading(true);

  try {
    await submitQuery(userText, conversationId);

    const res = await loadConversation(conversationId);
    const msgs = Array.isArray(res) ? res : res.messages || [];

    setMessages(
      msgs.map((m: any) => ({
        id: m.id,
        role: m.role,
        content: m.content,
        timestamp: new Date(m.created_at),
      }))
    );

  } catch (err) {
    console.error(err);
    setMessages(prev => prev.slice(0, -1));
  } finally {
    setIsLoading(false);
  }
};

const handleLogout = async () => {
  try {
    await logout()

    localStorage.clear();
    sessionStorage.clear();
    window.location.replace("/");

  } catch (err) {
    console.error(err);
  }
};


const GPTLoading = () => {
  return (
    <div className="flex items-center gap-2 text-slate-600">
      <span className="font-medium">Analyzing</span>

      <div className="flex gap-1">
        {[0, 1, 2].map((i) => (
          <motion.span
            key={i}
            animate={{ opacity: [0.2, 1, 0.2] }}
            transition={{
              repeat: Infinity,
              duration: 1,
              delay: i * 0.2,
            }}
            className="w-1.5 h-1.5 bg-slate-500 rounded-full"
          />
        ))}
      </div>
    </div>
  );
};

const formatMessage = (content: string) => {
  try {
    const parsed = JSON.parse(content);

    // TABLE
    if (parsed.format === "table" && Array.isArray(parsed.data)) {
      const rows = parsed.data;

      return (
        <div className="bg-white rounded-lg border overflow-hidden">
          <table className="text-sm w-full">
            <thead className="bg-slate-50">
              <tr>
                {Object.keys(rows[0]).map((k) => (
                  <th key={k} className="text-left px-3 py-2 font-semibold">
                    {k.replaceAll("_", " ").toUpperCase()}
                  </th>
                ))}
              </tr>
            </thead>

            <tbody>
              {rows.map((row: any, i: number) => (
                <tr key={i} className="border-t">
                  {Object.values(row).map((v: any, j) => (
                    <td key={j} className="px-3 py-2">
                      {String(v)}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
    }

    // CHART
   if (
  (parsed.format === "pie" ||
   parsed.format === "bar" ||
   parsed.format === "hist" ||
   parsed.format === "scatter") &&
  parsed.data
) {
      return (
     <div className="w-[700px] h-[420px] bg-white p-4 rounded-xl border">
        <ChartRenderer response={parsed} />
      </div>
      );
    }
    
  } catch (err) {
    // Not JSON → return plain text
  }

  return content;
};

function SettingsMenu({ onClose } : SettingsMenuProps) {
  return (
    <div className="absolute right-0  bottom-20 w-36 bg-white border border-slate-200 rounded-xl p-2 shadow-lg">
      <button className="w-full text-left px-3 py-2 hover:bg-stone-50 rounded">
        View Profile
      </button>

      <button  onClick={handleLogout} className="w-full text-left px-3 py-2 hover:bg-stone-50 rounded text-red-400">
        Logout
      </button>
    </div>
  );
}

  return (
    <div className="flex h-screen w-full bg-[#fdfdfd] text-slate-900 font-sans antialiased overflow-hidden">

      {/* SIDEBAR */}
      <AnimatePresence mode="wait">
        {isSidebarOpen && (
          <motion.aside
            initial={{ width: 0, opacity: 0 }}
            animate={{ width: 280, opacity: 1 }}
            exit={{ width: 0, opacity: 0 }}
            className="h-full bg-slate-50 border-r border-slate-200 flex flex-col hidden md:flex"
          >
            <div className="p-4 flex flex-col h-full">

              <button
                onClick={handleNewChat}
                className="flex items-center gap-3 w-full p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 mb-6"
              >
                <Plus size={18} />
                <span className="text-sm font-semibold">New Message</span>
              </button>

              {/* Conversations */}
              <div className="flex-1 overflow-y-auto space-y-1">
                <div className="px-3 mb-2">
                  <span className="text-[10px] font-bold text-slate-400 uppercase">
                    Recent Chats
                  </span>
                </div>

                {conversations.map((chat) => (
                  <button
                    key={chat.id}
                    onClick={() => openConversation(chat.id)}
                    className="group flex items-center gap-3 w-full p-2.5 rounded-lg hover:bg-slate-200/50"
                  >
                    <MessageSquare size={16} />
                    <span className="text-sm truncate flex-1">
                      {chat.title || "New Chat"}
                    </span>
                  </button>
                ))}
              </div>

              <div className="mt-auto pt-4 border-t border-slate-200 relative">
                <button className="flex items-center gap-3 w-full p-2 rounded-lg hover:bg-slate-200/60">
                  <div className="w-8 h-8 rounded-full bg-yellow-600 flex items-center justify-center text-white text-xs font-bold">
                    {localStorage.getItem("username")?.substring(0,1).toUpperCase()}
                  </div>
                  <span className="text-sm font-medium">{localStorage.getItem("username")}</span>
                  <Settings
                    size={16}
                    className="ml-auto text-slate-400 cursor-pointer"
                    onClick={(e) => {
                      e.stopPropagation();
                      setOpen(prev => !prev);
                    }}
                  />
                </button>
                {open && (
                  <div ref={menuRef}>
                    <SettingsMenu onClose={() => setOpen(false)} />
                  </div>
                )}
              </div>

            </div>
          </motion.aside>
        )}
      </AnimatePresence>

      {/* MAIN */}
      <main className="flex-1 flex flex-col bg-white relative">

        <header className="h-16 flex items-center justify-between px-6 border-b">
          <div className="flex items-center gap-4">
            <button onClick={() => setIsSidebarOpen(!isSidebarOpen)}>
              <PanelLeft size={20} />
            </button>
            <h2 className="font-semibold">NLQ Engine Bot</h2>
            <ChevronDown size={14} />
          </div>
        </header>

        {/* Messages */}
        <div ref={scrollRef} className="flex-1 overflow-y-auto py-8">
          <div className="max-w-3xl mx-auto px-6 space-y-8">
            {messages.map((m) => (
              <div key={m.id} className={`flex ${m.role === 'user' ? 'justify-end' : ''}`}>
               <div className={`p-4 rounded-2xl ${
                  m.role === "user"
                    ? "bg-slate-900 text-white"
                    : "bg-slate-100"
                }`}>
                  {formatMessage(m.content)}
                </div>
              </div>
            ))}

             {isLoading && (
            <div className="flex">
              <div className="p-4 rounded-2xl bg-slate-100">
                <GPTLoading />
              </div>
            </div>
          )}
          </div>
        </div>

        {/* INPUT */}
        <div className="p-6">
          <div className="max-w-3xl mx-auto relative">
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) =>
                e.key === 'Enter' &&
                !e.shiftKey &&
                (e.preventDefault(), handleSend())
              }
              rows={1}
              className="w-full border rounded-2xl p-4 pr-16"
            />

            <button
              onClick={handleSend}
              disabled={!input.trim()}
              className="absolute right-3 bottom-3 p-2 bg-slate-900 text-white rounded-xl"
            >
              <SendHorizontal size={20} />
            </button>
          </div>
        </div>

      </main>
    </div>
  );
}