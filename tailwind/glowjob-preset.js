// GlowJob Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Tailwind CSS v3:  module.exports = { presets: [require('./glowjob-preset.js')], ... }
// Classes: bg-gj-bg, text-gj-pink, border-gj-line, rounded-gj-card, bg-gj-neon, shadow-gj-glow, font-gj ...
module.exports = {
  theme: {
    extend: {
      colors: {
        gj: {
          'bg': '#120424',
          'deep': '#0B0218',
          'panel': '#1E0A36',
          'panel-hi': '#2A1248',
          'panel-top': '#341758',
          'card-sel': '#3A0F4E',
          'card-sel-hi': '#4A1458',
          'line': '#3A1F5C',
          'border': '#5A2F86',
          'pink': '#FF2EA6',
          'pink-soft': '#FF5EC4',
          'gold': '#FFD15C',
          'purple': '#8F2BFF',
          'violet': '#B94DFF',
          'text': '#F6EEFF',
          'muted': '#B9A3D6',
          'dim': '#5E4A78',
          'ok': '#6CFFC0',
          'warn': '#FFD15C',
          'err': '#FF5470',
          'on-accent': '#FFFFFF',
          'data-1': '#FF2EA6',
          'data-2': '#FFD15C',
          'data-3': '#6CFFC0',
          'data-4': '#B94DFF',
          'data-5': '#4DC9FF',
          'data-6': '#FF8A3D',
          'data-7': '#FF9EDB',
          'data-8': '#8F2BFF'
        }
      },
      borderRadius: {
        'gj-control': '8px',
        'gj-tile': '10px',
        'gj-card': '12px',
        'gj-large': '14px',
        'gj-pill': '999px'
      },
      backgroundImage: {
        'gj-neon': 'linear-gradient(90deg, #8F2BFF 0%, #FF2EA6 50%, #FFD15C 100%)'
      },
      boxShadow: {
        'gj-glow': '0 0 18px rgb(255 46 166 / 0.45)'
      },
      fontFamily: {
        gj: ['Segoe UI Variable Text', 'Segoe UI', 'system-ui', '-apple-system', 'Roboto', 'Helvetica Neue', 'Arial', 'sans-serif'],
        'gj-display': ['Segoe UI Variable Display', 'Segoe UI', 'system-ui', '-apple-system', 'Roboto', 'sans-serif'],
        'gj-mono': ['Cascadia Mono', 'Cascadia Code', 'Consolas', 'SFMono-Regular', 'Menlo', 'monospace']
      }
    }
  }
};
