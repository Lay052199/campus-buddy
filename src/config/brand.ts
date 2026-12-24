export const brand = {
  name: "人在商湖",
  school: "三亚学院",
  college: "商学院",
  campus: "主校区",
  slogan: "春风作伴，人在商湖",
  subtitle: "商学院江湖志",
} as const;

export const campusOptions = ["主校区", "北校区", "南校区"] as const;

export type Campus = (typeof campusOptions)[number];
