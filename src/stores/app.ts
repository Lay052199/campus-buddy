import { reactive } from "vue";
import type { Campus } from "@/config/brand";

export interface UserProfile {
  name: string;
  college: string;
  major: string;
  grade: string;
  bio: string;
}

export interface PrivacySettings {
  campusVisible: boolean;
  messagesAllowed: boolean;
  activityVisible: boolean;
  favoritesVisible: boolean;
}

interface AppState {
  campus: Campus;
  favorites: string[];
  readMessages: string[];
  draft: Record<string, string>;
  profile: UserProfile;
  privacy: PrivacySettings;
  hydrated: boolean;
}

const state = reactive<AppState>({
  campus: "主校区",
  favorites: [],
  readMessages: [],
  draft: {},
  profile: { name: "林同学", college: "商学院", major: "市场营销", grade: "2024级", bio: "山高水长，终会和更好的自己相遇。" },
  privacy: { campusVisible: true, messagesAllowed: true, activityVisible: false, favoritesVisible: false },
  hydrated: false,
});

function persist() {
  uni.setStorageSync("jianghu-app-state", {
    campus: state.campus,
    favorites: state.favorites,
    readMessages: state.readMessages,
    draft: state.draft,
    profile: state.profile,
    privacy: state.privacy,
  });
}

function hydrate() {
  if (state.hydrated) return;
  const saved = uni.getStorageSync("jianghu-app-state") as Partial<AppState> | undefined;
  if (saved) {
    state.campus = saved.campus || state.campus;
    state.favorites = saved.favorites || [];
    state.readMessages = saved.readMessages || [];
    state.draft = saved.draft || {};
    if (saved.profile) Object.assign(state.profile, saved.profile);
    if (saved.privacy) Object.assign(state.privacy, saved.privacy);
  }
  state.hydrated = true;
}

export function useAppStore() {
  hydrate();

  function setCampus(campus: Campus) {
    state.campus = campus;
    persist();
  }

  function toggleFavorite(id: string) {
    const index = state.favorites.indexOf(id);
    if (index >= 0) state.favorites.splice(index, 1);
    else state.favorites.push(id);
    persist();
  }

  function markMessageRead(id: string) {
    if (!state.readMessages.includes(id)) state.readMessages.push(id);
    persist();
  }

  function saveDraft(draft: Record<string, string>) {
    state.draft = { ...draft };
    persist();
  }

  function saveProfile(profile: UserProfile) {
    Object.assign(state.profile, profile);
    persist();
  }

  function updatePrivacy(key: keyof PrivacySettings, value: boolean) {
    state.privacy[key] = value;
    persist();
  }

  return {
    state,
    setCampus,
    toggleFavorite,
    markMessageRead,
    saveDraft,
    saveProfile,
    updatePrivacy,
  };
}
