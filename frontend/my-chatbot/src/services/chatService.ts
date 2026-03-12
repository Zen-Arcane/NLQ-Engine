import api from '@/config/api';

export const createConversation = async () => {
  const res = await api.post("chats/conversation/create", {}, {
    withCredentials: true
  });
  return res.data;
};

export const submitQuery = async (query: string, conversation_id: string) => {
  const res = await api.post(
    "generator/submitQuery",
    { query, conversation_id },
    { withCredentials: true }
  );
  return res.data;
};


export const loadConversation = async (id: string) => {
  const res = await api.get(`chats/conversation/${id}`, {
    withCredentials: true,
  });
  return res.data;
};

export const getUserConversations = async () => {
  const res = await api.get(`chats/conversations`, {
    withCredentials: true,
  });
  return res.data;
};

