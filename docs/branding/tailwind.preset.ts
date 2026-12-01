// Preset de Tailwind con la marca NEXO. Uso: presets: [nexoPreset] en tailwind.config.ts
export const nexoPreset = {
  theme: {
    extend: {
      colors: {
        ink: "#0B1B3A",
        nexo: { DEFAULT: "#2547E8", deep: "#1B35B8", light: "#E8ECFF" },
        mint: { DEFAULT: "#12C28D", fg: "#087A58", bg: "#E3F7F0" },
        mist: "#F5F7FB",
        line: "#E3E8F2",
        slate: { nx: "#5B6785" },
        warn: { fg: "#8A5300", bg: "#FFF4DB" },
        danger: { fg: "#B3262E", bg: "#FDECEC" },
      },
      fontFamily: {
        display: ['"Plus Jakarta Sans"', "Inter", "system-ui", "sans-serif"],
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ['"JetBrains Mono"', "ui-monospace", "monospace"],
      },
      borderRadius: { nx: "12px" },
    },
  },
};
