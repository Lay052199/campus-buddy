import { serviceItems, type ServiceItem, type ServiceStatus, type ServiceType } from "@/data/mock";

export interface HomeSummary {
  activeJobs: number;
  activeTasks: number;
  goods: number;
  unreadMessages: number;
}

export interface PublishPayload {
  type: ServiceType;
  title: string;
  detail: string;
  location: string;
  time?: string;
  value?: string;
  people?: string;
  contact: string;
  images: string[];
}

export async function getHomeSummary(): Promise<HomeSummary> {
  return {
    activeJobs: serviceItems.filter((item) => item.type === "job" && item.status === "active").length,
    activeTasks: serviceItems.filter((item) => item.type === "task" && item.status === "active").length,
    goods: serviceItems.filter((item) => item.type === "used" && item.status === "active").length,
    unreadMessages: 7,
  };
}

export async function listPosts(params: { type?: ServiceType; status?: ServiceStatus; keyword?: string } = {}): Promise<ServiceItem[]> {
  const query = params.keyword?.trim().toLowerCase();
  return serviceItems.filter((item) => {
    if (params.type && item.type !== params.type) return false;
    if (params.status && item.status !== params.status) return false;
    return !query || `${item.title} ${item.summary} ${item.location}`.toLowerCase().includes(query);
  });
}

export async function createPost(payload: PublishPayload): Promise<{ id: string; status: "pending" }> {
  return { id: `draft-${Date.now()}`, status: "pending" };
}
