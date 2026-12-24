import { runtime } from "@/config/runtime";

export interface ApiResponse<T> {
  code: number;
  message: string;
  data: T;
}

export interface RequestOptions {
  method?: "GET" | "POST" | "PUT" | "DELETE";
  data?: Record<string, unknown>;
  header?: Record<string, string>;
}

export function request<T>(url: string, options: RequestOptions = {}) {
  return new Promise<T>((resolve, reject) => {
    uni.request({
      url: `${runtime.apiBaseUrl}${url}`,
      method: options.method || "GET",
      data: options.data,
      header: { "content-type": "application/json", ...options.header },
      success: (result) => {
        const response = result.data as ApiResponse<T>;
        if (result.statusCode >= 200 && result.statusCode < 300 && (!response || response.code === 0)) resolve(response?.data ?? result.data as T);
        else reject(new Error(response?.message || `请求失败：${result.statusCode}`));
      },
      fail: reject,
    });
  });
}
