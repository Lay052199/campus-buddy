import { reactive } from "vue";
import { assetPath } from "@/config/asset-manifest";

export interface PrivateChatMessage {
  id: string;
  sender: "self" | "other";
  text: string;
  time: string;
  day: string;
}

export interface PrivateConversation {
  id: string;
  image: string;
  title: string;
  related: string;
  lastMessage: string;
  time: string;
  messages: PrivateChatMessage[];
}

const todayLabel = () => {
  const now = new Date();
  return `${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}`;
};

export const privateConversations = reactive<PrivateConversation[]>([
  {
    id: "message-private",
    image: assetPath("profileAvatarFrame"),
    title: "林晚同学",
    related: "校园活动协助",
    lastMessage: "同学！周六的活动还需要帮手吗？我可以～",
    time: "昨天 22:08",
    messages: [
      { id: "private-message-1", sender: "other", text: "同学！周六的活动还需要帮手吗？我可以～", time: "22:08", day: "昨天" },
    ],
  },
]);

export function getPrivateConversation(id: string) {
  return privateConversations.find((conversation) => conversation.id === id);
}

export function sendPrivateMessage(conversation: PrivateConversation, text: string) {
  const time = todayLabel();
  conversation.messages.push({
    id: `private-message-${Date.now()}`,
    sender: "self",
    text,
    time,
    day: "今天",
  });
  conversation.lastMessage = text;
  conversation.time = `今天 ${time}`;
}
