import type { ServiceStatus, ServiceType } from "@/data/mock";

export interface UserProfile {
  id: string;
  nickname: string;
  school: string;
  college: string;
  major: string;
  grade: string;
  signature: string;
  verified: boolean;
}

export interface StudentVerification {
  status: "unverified" | "reviewing" | "verified" | "rejected";
  submittedAt?: string;
  reason?: string;
}

export interface ServicePostPayload {
  type: ServiceType;
  title: string;
  detail: string;
  location: string;
  time?: string;
  value?: string;
  people?: number;
  images: string[];
  status: ServiceStatus;
}

export interface MessageGroup {
  id: string;
  title: string;
  unreadCount: number;
  latestAt: string;
}

export interface ReportRecord {
  id: string;
  postId: string;
  reason: string;
  status: "pending" | "resolved" | "dismissed";
}
