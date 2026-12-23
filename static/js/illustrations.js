/* Cohesive warm flat-vector SVG illustrations (same warm terracotta / sage / amber style) */
const Illustrations = {
  get(key) {
    const wrap = (inner) =>
      `<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${inner}</svg>`;

    const map = {
      mom: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FDECE3"/>
        <circle cx="60" cy="46" r="20" fill="#F6C8A8"/>
        <path d="M38 46c0-16 10-26 22-26s22 10 22 26c-4-8-12-12-22-12s-18 4-22 12z" fill="#4A362C"/>
        <circle cx="53" cy="46" r="2.3" fill="#2C2A29"/><circle cx="67" cy="46" r="2.3" fill="#2C2A29"/>
        <path d="M54 54c3 3 9 3 12 0" stroke="#D4623F" stroke-width="2.6" stroke-linecap="round"/>
        <path d="M34 94c4-18 14-26 26-26s22 8 26 26" fill="#D4623F"/>
        <path d="M84 30c4-5 10-1 8 5-2 5-8 8-8 8s-6-3-8-8c-2-6 4-10 8-5z" fill="#E11D48"/>
      `),
      horse: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5EFE6"/>
        <rect x="34" y="54" width="46" height="24" rx="12" fill="#B97A56"/>
        <path d="M70 58L82 32l12 8-6 18z" fill="#B97A56"/>
        <path d="M74 34c-4-4-10 2-12 12" stroke="#5C3A28" stroke-width="5" stroke-linecap="round"/>
        <circle cx="83" cy="41" r="2.3" fill="#2C2A29"/>
        <rect x="38" y="74" width="7" height="22" rx="3.5" fill="#8E593C"/>
        <rect x="68" y="74" width="7" height="22" rx="3.5" fill="#8E593C"/>
        <path d="M34 62c-10 2-14 10-12 18" stroke="#5C3A28" stroke-width="5" stroke-linecap="round"/>
      `),
      sesame: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <path d="M60 94V30" stroke="#2E7D54" stroke-width="4" stroke-linecap="round"/>
        <ellipse cx="46" cy="52" rx="12" ry="6" transform="rotate(-25 46 52)" fill="#4D9E73"/>
        <ellipse cx="74" cy="46" rx="12" ry="6" transform="rotate(25 74 46)" fill="#4D9E73"/>
        <ellipse cx="46" cy="70" rx="12" ry="6" transform="rotate(-25 46 70)" fill="#2E7D54"/>
        <ellipse cx="74" cy="66" rx="12" ry="6" transform="rotate(25 74 66)" fill="#2E7D54"/>
        <circle cx="60" cy="28" r="7" fill="#EAB308"/>
      `),
      scold: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FEEBEB"/>
        <circle cx="52" cy="64" r="24" fill="#F6C8A8"/>
        <path d="M42 56l7 4M62 56l-7 4" stroke="#2C2A29" stroke-width="3" stroke-linecap="round"/>
        <ellipse cx="52" cy="74" rx="7" ry="5" fill="#C53030"/>
        <path d="M80 32l12-6-5 14 11 2-14 10" stroke="#C53030" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      good: wrap(`
        <circle cx="60" cy="60" r="52" fill="#E8F5EE"/>
        <path d="M44 62h10v28H44a6 6 0 01-6-6V68a6 6 0 016-6z" fill="#2E7D54"/>
        <path d="M54 62l8-20a6 6 0 0111 4l-3 14h14a6 6 0 016 7l-4 17a7 7 0 01-7 6H54V62z" fill="#D4623F"/>
      `),
      you: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <circle cx="60" cy="44" r="16" fill="#F6C8A8"/>
        <path d="M36 92c3-17 13-25 24-25s21 8 24 25" fill="#2563EB"/>
        <circle cx="54" cy="44" r="2.2" fill="#2C2A29"/><circle cx="66" cy="44" r="2.2" fill="#2C2A29"/>
        <path d="M55 51c3 3 7 3 10 0" stroke="#2C2A29" stroke-width="2.4" stroke-linecap="round"/>
      `),
      me: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E6"/>
        <circle cx="60" cy="44" r="16" fill="#F6C8A8"/>
        <path d="M36 92c3-17 13-25 24-25s21 8 24 25" fill="#D4623F"/>
        <circle cx="54" cy="44" r="2.2" fill="#2C2A29"/><circle cx="66" cy="44" r="2.2" fill="#2C2A29"/>
        <path d="M54 51c3 3 9 3 12 0" stroke="#2C2A29" stroke-width="2.4" stroke-linecap="round"/>
      `),
      rest: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <rect x="66" y="48" width="12" height="46" rx="4" fill="#8B5A3C"/>
        <circle cx="72" cy="38" r="22" fill="#3D8B62"/>
        <circle cx="58" cy="44" r="14" fill="#52A378"/>
        <circle cx="44" cy="66" r="9" fill="#F6C8A8"/>
        <path d="M36 92c2-11 8-17 16-17h8v17H36z" fill="#D4623F"/>
      `),
      bright: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF8EB"/>
        <circle cx="46" cy="58" r="18" fill="#F59E0B"/>
        <path d="M78 40a18 18 0 100 36 14 14 0 110-36z" fill="#2563EB"/>
        <path d="M46 32v-6M46 90v-6M20 58h-6M30 40l-4-4" stroke="#F59E0B" stroke-width="3.5" stroke-linecap="round"/>
      `),
      look: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <path d="M24 66c9-15 22-22 36-22s27 7 36 22c-9 15-22 22-36 22S33 81 24 66z" fill="#FFFFFF" stroke="#2563EB" stroke-width="4"/>
        <circle cx="60" cy="66" r="12" fill="#2563EB"/>
        <circle cx="64" cy="62" r="4" fill="#FFFFFF"/>
        <path d="M34 38h52" stroke="#D4623F" stroke-width="7" stroke-linecap="round"/>
      `),
      person: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5F3FF"/>
        <circle cx="60" cy="34" r="12" fill="#7C3AED"/>
        <path d="M60 48v24M60 56l-18 12M60 56l18 12M60 72l-14 22M60 72l14 22" stroke="#7C3AED" stroke-width="7" stroke-linecap="round"/>
      `),
      tree: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <rect x="54" y="64" width="12" height="32" rx="4" fill="#8B5A3C"/>
        <circle cx="60" cy="44" r="24" fill="#2E7D54"/>
        <circle cx="44" cy="54" r="14" fill="#469A6E"/>
        <circle cx="76" cy="54" r="14" fill="#469A6E"/>
      `),
      student: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <polygon points="60,24 94,40 60,56 26,40" fill="#1D4ED8"/>
        <path d="M38 48v16c0 8 10 14 22 14s22-6 22-14V48" fill="#3B82F6"/>
        <path d="M90 42v22" stroke="#F59E0B" stroke-width="4" stroke-linecap="round"/>
        <circle cx="90" cy="66" r="4" fill="#F59E0B"/>
      `),
      teacher: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <rect x="26" y="30" width="68" height="44" rx="8" fill="#2E7D54" stroke="#8B5A3C" stroke-width="5"/>
        <path d="M38 46h28M38 58h42" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
        <rect x="44" y="78" width="32" height="12" rx="6" fill="#D4623F"/>
      `),
      vietnam: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FEEBEB"/>
        <rect x="24" y="34" width="72" height="52" rx="8" fill="#DA251D"/>
        <polygon points="60,44 64,56 77,56 66,64 70,76 60,68 50,76 54,64 43,56 56,56" fill="#FFCD00"/>
      `),
      thanks: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E6"/>
        <path d="M60 88s-28-16-28-36c0-10 8-18 17-18 5 0 9 3 11 7 2-4 6-7 11-7 9 0 17 8 17 18 0 20-28 36-28 36z" fill="#D4623F"/>
      `),
      clothes: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF1F2"/>
        <path d="M44 30l-20 14 9 14 9-5v37h36V53l9 5 9-14-20-14-8 8H52l-8-8z" fill="#E11D48"/>
        <circle cx="60" cy="52" r="3" fill="#FFF"/><circle cx="60" cy="64" r="3" fill="#FFF"/>
      `),
      pretty: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF8EB"/>
        <path d="M60 22l8 24 24 8-24 8-8 24-8-24-24-8 24-8 8-24z" fill="#F59E0B"/>
        <circle cx="88" cy="34" r="5" fill="#D4623F"/>
        <circle cx="32" cy="84" r="4" fill="#2E7D54"/>
      `),
      friend: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <circle cx="44" cy="46" r="12" fill="#F6C8A8"/>
        <circle cx="76" cy="46" r="12" fill="#F6C8A8"/>
        <path d="M26 88c2-14 9-22 18-22s16 8 18 22" fill="#2E7D54"/>
        <path d="M58 88c2-14 9-22 18-22s16 8 18 22" fill="#D4623F"/>
      `),
      book: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF7ED"/>
        <rect x="30" y="28" width="60" height="64" rx="8" fill="#D4623F"/>
        <rect x="38" y="28" width="48" height="64" rx="6" fill="#FFFFFF" stroke="#D4623F" stroke-width="3"/>
        <path d="M48 46h28M48 58h28M48 70h18" stroke="#D4623F" stroke-width="3.5" stroke-linecap="round"/>
      `),
      library: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5F3FF"/>
        <polygon points="60,24 94,44 26,44" fill="#7C3AED"/>
        <rect x="32" y="44" width="10" height="36" fill="#A78BFA"/>
        <rect x="55" y="44" width="10" height="36" fill="#A78BFA"/>
        <rect x="78" y="44" width="10" height="36" fill="#A78BFA"/>
        <rect x="24" y="80" width="72" height="10" rx="4" fill="#5B21B6"/>
      `),
      eat: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF8EB"/>
        <path d="M26 62h68c0 18-15 30-34 30S26 80 26 62z" fill="#D4623F"/>
        <path d="M36 62c0-12 11-20 24-20s24 8 24 20" fill="#FFFFFF" stroke="#E8E1D6" stroke-width="3"/>
        <path d="M56 32l24-12M62 38l24-8" stroke="#8B5A3C" stroke-width="4" stroke-linecap="round"/>
      `),
      tea: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF7F2"/>
        <path d="M32 52h46v22c0 12-10 20-23 20S32 86 32 74V52z" fill="#2E7D54"/>
        <path d="M78 58h8a8 8 0 010 16h-8" stroke="#2E7D54" stroke-width="5" fill="none"/>
        <path d="M46 42c0-6 5-6 5-12M60 42c0-6 5-6 5-12" stroke="#9CA3AF" stroke-width="3" stroke-linecap="round"/>
      `),
      home: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E6"/>
        <polygon points="60,24 94,54 26,54" fill="#D4623F"/>
        <rect x="34" y="54" width="52" height="36" rx="4" fill="#FFFFFF" stroke="#D4623F" stroke-width="4"/>
        <rect x="52" y="66" width="16" height="24" rx="2" fill="#8B5A3C"/>
      `),
      walk: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <circle cx="62" cy="30" r="10" fill="#2563EB"/>
        <path d="M60 42l-4 22-16 24M56 64l18 24M58 48l-16 10M60 48l16 8" stroke="#2563EB" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      run: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E6"/>
        <circle cx="72" cy="30" r="10" fill="#D4623F"/>
        <path d="M68 42l-10 20-22 14M58 62l18 14-6 16M64 46l-18 2M66 46l18 10" stroke="#D4623F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M22 50h14M18 62h12" stroke="#EAB308" stroke-width="4" stroke-linecap="round"/>
      `),
      compare: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5F3FF"/>
        <rect x="30" y="52" width="22" height="40" rx="6" fill="#A78BFA"/>
        <rect x="66" y="30" width="22" height="62" rx="6" fill="#7C3AED"/>
      `),
      speak: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECFEFF"/>
        <rect x="24" y="34" width="54" height="38" rx="14" fill="#0891B2"/>
        <polygon points="38,72 32,86 50,72" fill="#0891B2"/>
        <path d="M84 44c5 5 5 15 0 20M92 38c8 9 8 23 0 32" stroke="#D4623F" stroke-width="4" stroke-linecap="round"/>
      `),
      tones: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF8EB"/>
        <path d="M24 38h72" stroke="#C53030" stroke-width="5" stroke-linecap="round"/>
        <path d="M24 62l72-14" stroke="#B45309" stroke-width="5" stroke-linecap="round"/>
        <path d="M24 72l36 16 36-18" stroke="#15803D" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M28 84l64 12" stroke="#1D4ED8" stroke-width="5" stroke-linecap="round"/>
      `),
      greeting: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E6"/>
        <rect x="22" y="32" width="44" height="30" rx="12" fill="#D4623F"/>
        <rect x="54" y="54" width="44" height="30" rx="12" fill="#2E7D54"/>
        <text x="44" y="52" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">你好</text>
        <text x="76" y="74" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">您好</text>
      `),
      park: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECF7F1"/>
        <rect x="34" y="58" width="10" height="30" rx="3" fill="#8B5A3C"/>
        <circle cx="39" cy="44" r="18" fill="#1E7A4F"/>
        <rect x="74" y="64" width="10" height="24" rx="3" fill="#8B5A3C"/>
        <circle cx="79" cy="52" r="15" fill="#3B9B6E"/>
        <circle cx="82" cy="28" r="8" fill="#F59E0B"/>
        <path d="M22 88h76" stroke="#A7D7BE" stroke-width="5" stroke-linecap="round"/>
      `),
      shop: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E9"/>
        <rect x="26" y="48" width="68" height="40" rx="8" fill="#FFFFFF" stroke="#C94A2E" stroke-width="3.5"/>
        <path d="M22 48l8-18h60l8 18z" fill="#C94A2E"/>
        <rect x="38" y="62" width="18" height="26" rx="3" fill="#FDE6D8"/>
        <rect x="64" y="62" width="18" height="14" rx="3" fill="#EFF6FF" stroke="#93C5FD" stroke-width="2"/>
      `),
      dining: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF7EB"/>
        <path d="M26 64h68c0 17-15 28-34 28S26 81 26 64z" fill="#C94A2E"/>
        <path d="M36 64c0-11 11-18 24-18s24 7 24 18" fill="#FFFFFF" stroke="#E8E1D6" stroke-width="3"/>
        <path d="M48 36c0-5 4-5 4-10M60 34c0-5 4-5 4-10M72 36c0-5 4-5 4-10" stroke="#D97706" stroke-width="3" stroke-linecap="round"/>
      `),
      /* 10 Lively HSK 4A Textbook Chapter Illustrations */
      u1_love: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF0F3"/>
        <circle cx="42" cy="52" r="12" fill="#F6C8A8"/>
        <circle cx="78" cy="52" r="12" fill="#F6C8A8"/>
        <path d="M25 90c2-14 8-22 17-22s15 8 17 22" fill="#E11D48"/>
        <path d="M61 90c2-14 8-22 17-22s15 8 17 22" fill="#2563EB"/>
        <path d="M60 44s-13-8-13-17a7 7 0 0113-3.5A7 7 0 0173 27c0 9-13 17-13 17z" fill="#F43F5E"/>
      `),
      u2_friends: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECFDF5"/>
        <rect x="26" y="66" width="68" height="8" rx="4" fill="#92400E"/>
        <rect x="34" y="44" width="20" height="22" rx="5" fill="#1E7A4F"/>
        <rect x="66" y="44" width="20" height="22" rx="5" fill="#C94A2E"/>
        <path d="M44 38c0-4 3-4 3-8M76 38c0-4 3-4 3-8" stroke="#9CA3AF" stroke-width="2.5" stroke-linecap="round"/>
        <circle cx="60" cy="30" r="9" fill="#F59E0B"/>
        <path d="M56 30l3 3 5-6" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      u3_interview: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <rect x="28" y="34" width="64" height="52" rx="10" fill="#FFFFFF" stroke="#2563EB" stroke-width="3.5"/>
        <circle cx="46" cy="54" r="9" fill="#F6C8A8"/>
        <path d="M62 48h20M62 58h16M38 72h44" stroke="#93C5FD" stroke-width="4" stroke-linecap="round"/>
        <circle cx="88" cy="36" r="12" fill="#1E7A4F"/>
        <path d="M83 36l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      u4_career: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFFBEB"/>
        <path d="M26 84l20-20 14 10 26-32" stroke="#D97706" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <polygon points="88,36 74,40 84,50" fill="#D97706"/>
        <circle cx="46" cy="64" r="6" fill="#C94A2E"/>
        <circle cx="60" cy="74" r="6" fill="#1E7A4F"/>
        <circle cx="38" cy="38" r="12" fill="#F59E0B"/>
        <text x="38" y="43" text-anchor="middle" fill="#fff" font-size="14" font-weight="800">¥</text>
      `),
      u5_shopping: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E9"/>
        <path d="M32 46h56l-6 44H38l-6-44z" fill="#C94A2E"/>
        <path d="M46 46v-8a14 14 0 0128 0v8" stroke="#9A3412" stroke-width="4.5" fill="none"/>
        <circle cx="82" cy="40" r="13" fill="#1E7A4F"/>
        <text x="82" y="44" text-anchor="middle" fill="#fff" font-size="11" font-weight="800">对!</text>
      `),
      u6_market: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5F3FF"/>
        <rect x="28" y="44" width="64" height="44" rx="10" fill="#7C3AED"/>
        <path d="M24 44l8-16h56l8 16z" fill="#F59E0B"/>
        <circle cx="60" cy="66" r="13" fill="#FFFFFF"/>
        <path d="M54 66l4 4 8-8" stroke="#7C3AED" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      u7_health: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECFDF5"/>
        <path d="M60 88s-28-16-28-36c0-10 8-18 17-18 5 0 9 3 11 7 2-4 6-7 11-7 9 0 17 8 17 18 0 20-28 36-28 36z" fill="#1E7A4F"/>
        <path d="M38 56h12l5-10 8 18 5-8h14" stroke="#FFFFFF" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
      `),
      u8_beauty: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECFEFF"/>
        <rect x="24" y="42" width="72" height="46" rx="12" fill="#0891B2"/>
        <path d="M44 42l6-10h20l6 10" fill="#0E7490"/>
        <circle cx="60" cy="65" r="15" fill="#FFFFFF"/>
        <circle cx="60" cy="65" r="9" fill="#F59E0B"/>
        <circle cx="80" cy="52" r="3.5" fill="#FDE68A"/>
      `),
      u9_rainbow: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <path d="M24 74a36 36 0 0172 0" stroke="#E11D48" stroke-width="6" fill="none" stroke-linecap="round"/>
        <path d="M32 74a28 28 0 0156 0" stroke="#F59E0B" stroke-width="6" fill="none" stroke-linecap="round"/>
        <path d="M40 74a20 20 0 0140 0" stroke="#1E7A4F" stroke-width="6" fill="none" stroke-linecap="round"/>
        <circle cx="84" cy="34" r="11" fill="#FBBF24"/>
        <rect x="22" y="72" width="76" height="14" rx="7" fill="#FFFFFF"/>
      `),
      u10_happiness: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF7ED"/>
        <circle cx="60" cy="60" r="32" fill="#FBBF24"/>
        <circle cx="49" cy="54" r="3.5" fill="#2C2A29"/>
        <circle cx="71" cy="54" r="3.5" fill="#2C2A29"/>
        <path d="M46 66c4 8 24 8 28 0" stroke="#C94A2E" stroke-width="4" stroke-linecap="round"/>
        <circle cx="40" cy="63" r="4.5" fill="#FB7185" opacity="0.5"/>
        <circle cx="80" cy="63" r="4.5" fill="#FB7185" opacity="0.5"/>
      `),
      sk_listen: wrap(`
        <circle cx="60" cy="60" r="52" fill="#EFF6FF"/>
        <path d="M30 66v-8a30 30 0 0160 0v8" stroke="#1D4ED8" stroke-width="6" fill="none"/>
        <rect x="24" y="60" width="14" height="24" rx="7" fill="#2563EB"/>
        <rect x="82" y="60" width="14" height="24" rx="7" fill="#2563EB"/>
        <path d="M48 64v8M56 56v24M64 60v16M72 64v8" stroke="#C94A2E" stroke-width="4" stroke-linecap="round"/>
      `),
      sk_speak: wrap(`
        <circle cx="60" cy="60" r="52" fill="#FFF2E9"/>
        <rect x="48" y="28" width="24" height="38" rx="12" fill="#C94A2E"/>
        <path d="M36 58a24 24 0 0048 0M60 82v12M48 94h24" stroke="#9A3412" stroke-width="5" stroke-linecap="round" fill="none"/>
      `),
      sk_read: wrap(`
        <circle cx="60" cy="60" r="52" fill="#ECFDF5"/>
        <path d="M24 36h30a8 8 0 018 8v44a6 6 0 00-6-6H24V36z" fill="#1E7A4F"/>
        <path d="M96 36H66a8 8 0 00-8 8v44a6 6 0 016-6h32V36z" fill="#3B9B6E"/>
        <path d="M32 50h18M32 62h18M70 50h18M70 62h14" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>
      `),
      sk_write: wrap(`
        <circle cx="60" cy="60" r="52" fill="#F5F3FF"/>
        <rect x="28" y="28" width="54" height="66" rx="8" fill="#FFFFFF" stroke="#6D28D9" stroke-width="3.5"/>
        <path d="M38 46h30M38 58h24M38 70h18" stroke="#C4B5FD" stroke-width="4" stroke-linecap="round"/>
        <path d="M62 76l26-26 8 8-26 26-10 2z" fill="#C94A2E"/>
      `),
    };

    return map[key] || map.pretty;
  },

  /* Real-world CC photographs (Openverse/Flickr/StockSnap) & Iconic real internet memes (Imgflip) */
  CHAPTER_MEDIA: {
    1: {
      key: "u1_love",
      img: "./static/img/units/u1_love.jpg?v=10",
      meme_zh: "“简单的爱情：雨天撑同一把伞，不管走多远都不怕淋湿！”",
      meme_vi: "简单的爱情: trời mưa chung một chiếc ô, 不仅 hợp tính cách 而且 đi bên nhau bình yên!",
    },
    2: {
      key: "u2_friends",
      img: "./static/img/units/u2_friends.jpg?v=10",
      meme_zh: "“真正的朋友：平时各自忙碌，一见面碰杯聊天就停不下来！”",
      meme_vi: "真正的朋友: bình thường mỗi người một việc, hễ gặp nâng ly ăn tối là nói không dừng!",
    },
    3: {
      key: "u3_interview",
      img: "./static/img/units/u3_interview.jpg?v=10",
      meme_zh: "“表面礼貌微笑：没问题！内心慌张：经理对我印象到底怎么样？！”",
      meme_vi: "Ngoài mặt cười lịch sự kiểu bác Harold, trong lòng gào thét: “经理 thấy mình thế nào rồi?!”",
    },
    4: {
      key: "u4_career",
      img: "./static/img/units/u4_career.jpg?v=10",
      meme_zh: "“工作再忙也要稳住心态：不要太着急，先把经验慢慢积累起来！”",
      meme_vi: "Deadline cháy xung quanh vẫn nhấp cà phê: “Đừng quá 着急, cứ tích lũy 经验 đã!”",
    },
    5: {
      key: "u5_shopping",
      img: "./static/img/units/u5_shopping.jpg?v=10",
      meme_zh: "“理智告诉自己‘只买对的’，结果看到‘全场打折’眼睛立刻飘过去了！”",
      meme_vi: "Lý trí bảo “只买对的” (bạn gái), vừa thấy biển SALE 50% (áo đỏ) là quay đầu liền!",
    },
    6: {
      key: "u6_market",
      img: "./static/img/units/u6_market.jpg?v=10",
      meme_zh: "“质量有保证的好货 vs 图便宜买来的次品：果然是一分钱一分货！”",
      meme_vi: "Hàng chất lượng xịn (Doge cơ bắp) vs Hàng ham rẻ 3 ngày hỏng (Cheems): đúng 一分钱一分货!",
    },
    7: {
      key: "u7_health",
      img: "./static/img/units/u7_health.jpg?v=10",
      meme_zh: "“理智：快去锻炼、早睡早起！ 晚上十点的我：再吃一顿夜宵嘛……”",
      meme_vi: "Lý trí hét: “Tập thể dục, ngủ sớm đi!” — Bản thân lúc 10h đêm (mèo trắng): ngồi nhìn dĩa đồ ăn...",
    },
    8: {
      key: "u8_beauty",
      img: "./static/img/units/u8_beauty.jpg?v=10",
      meme_zh: "“生活中不缺少美——你看连落叶堆里的橘猫都自带主角光环！”",
      meme_vi: "生活中不缺少美 — chỉ cần chậm lại là thấy chú mèo cam giữa lá thu cũng tỏa sáng!",
    },
    9: {
      key: "u9_rainbow",
      img: "./static/img/units/u9_rainbow.jpg?v=10",
      meme_zh: "“考前刷题再累也别放弃，坚持下去，阳光和彩虹总在风雨后！”",
      meme_vi: "Ôn HSK 4 có gặp bão cũng đừng bỏ cuộc — cứ 坚持 đi rồi 阳光总在风雨后!",
    },
    10: {
      key: "u10_happiness",
      img: "./static/img/units/u10_happiness.jpg?v=10",
      meme_zh: "“幸福的标准其实很简单：一杯热饮、几块饼干、和一本好书。”",
      meme_vi: "Tiêu chuẩn 幸福 giản dị thôi: ly trà sữa ấm, vài chiếc bánh quy và một cuốn sách hay!",
    },
  },

  MEMES: {
    eureka: "./static/img/memes/meme_eureka.jpg?v=10",
    struggle: "./static/img/memes/meme_struggle.jpg?v=10",
    victory: "./static/img/memes/meme_victory.jpg?v=10",
    speaking: "./static/img/memes/meme_speaking.jpg?v=10",
  },

  chapterMedia(unitNoOrKey) {
    if (typeof unitNoOrKey === "number" && this.CHAPTER_MEDIA[unitNoOrKey]) {
      return this.CHAPTER_MEDIA[unitNoOrKey];
    }
    const str = String(unitNoOrKey || "");
    const found = Object.values(this.CHAPTER_MEDIA).find((m) => m.key === str);
    return found || this.CHAPTER_MEDIA[1];
  },

  renderFeedbackMeme(ok, explainText = "") {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const okImgs = [this.MEMES.victory, this.MEMES.eureka];
    const img = ok ? okImgs[Math.floor(Math.random() * okImgs.length)] : this.MEMES.struggle;
    const okQuotes = isZh
      ? ["太棒了！敬你一杯，HSK 4 稳稳拿捏！", "回答正确！动脑筋果然一下子就通了！", "完全掌握！继续保持这种节奏！"]
      : ["Chuẩn không cần chỉnh! 厉害了 — nâng ly chúc mừng bạn!", "Đỉnh quá! Não HSK 4 bật chế độ thông thái ngay lập tức!", "Chính xác! Cứ đà này qua HSK 4 nhẹ tênh!"];
    const retryQuotes = isZh
      ? ["哎呀差点被陷阱骗到……快悄悄看一眼解析记住它！", "没关系！看一遍提示，下次遇到绝对不会再错！"]
      : ["Á á suýt bị bẫy HSK 4 lừa — liếc nhanh giải thích rồi ghi nhớ liền nhé!", "Chưa đúng lắm — xem mẹo bên dưới rồi phục thù câu sau ngay!"];
    const pool = ok ? okQuotes : retryQuotes;
    const quote = pool[Math.floor(Math.random() * pool.length)];
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    return `
      <div class="meme-feedback-card ${ok ? "ok" : "retry"}">
        <img src="${img}" alt="" class="meme-avatar" loading="lazy" />
        <div class="meme-fb-body" style="flex:1">
          <div class="meme-fb-quote">${ok ? "✓ " : "😅 "}${esc(quote)}</div>
          ${explainText ? `<div class="meme-fb-explain">${esc(explainText)}</div>` : ""}
        </div>
        <img src="${ok ? CatStickers.IMG.high : CatStickers.IMG.encourage}" alt="" class="cat-stamp" loading="lazy" />
      </div>
    `;
  },

  renderSpeakingMeme(unitNo = 1) {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    const cap = isZh
      ? "“拿起麦克风大胆开口！你也可以像主持人一样自信讲汉语！”"
      : "“Cầm mic lên và tự tin nói to như MC — nói ra thành tiếng mới nhớ lâu!”";
    return `
      <div class="speaking-meme-chip">
        <img src="${this.MEMES.speaking}" alt="" class="speaking-meme-img" loading="lazy" />
        <div style="text-align:left; font-size:13px; color:var(--text-muted); line-height:1.45">
          <strong style="color:var(--text-main); display:block; margin-bottom:2px">🎙️ ${isZh ? `第${unitNo}课 · 口语打卡` : `Bài ${unitNo} · Góc Meme Luyện Nói`}</strong>
          ${esc(cap)}
        </div>
      </div>
    `;
  },
};

/* Cute 3D Cat Stickers (Microsoft Fluent UI Emoji — MIT License) for High Scores & Gentle Encouragement */
const CatStickers = {
  IMG: {
    high: "./static/img/stickers/cat_high.png?v=11",
    good: "./static/img/stickers/cat_good.png?v=11",
    cheer: "./static/img/stickers/cat_cheer.png?v=11",
    encourage: "./static/img/stickers/cat_encourage.png?v=11",
    companion: "./static/img/stickers/cat_companion.png?v=11",
  },

  forScore(score) {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const n = Number(score) || 0;
    if (n >= 85) {
      return {
        tier: "high",
        img: this.IMG.high,
        title: isZh ? "太厉害啦！满分猫咪为你点赞 ✨" : "Xuất sắc quá! Mèo tim thả ngàn sao ✨",
        sub: isZh ? "高分达成，继续保持超棒的手感！" : "Điểm cực cao — giữ vững phong độ HSK 4 này nhé!",
      };
    }
    if (n >= 70) {
      return {
        tier: "good",
        img: this.IMG.good,
        title: isZh ? "表现很棒！小猫笑眯眯 🐾" : "Làm tốt lắm! Bé mèo cười tít mắt 🐾",
        sub: isZh ? "再冲刺一点就能拿超高分啦！" : "Thêm chút nữa thôi là chạm mốc xuất sắc rồi!",
      };
    }
    return {
      tier: "encourage",
      img: this.IMG.encourage,
      title: isZh ? "别灰心！小猫陪你一起进步 🐾" : "Cố lên nhé! Bé mèo luôn cổ vũ bạn 🐾",
      sub: isZh ? "看一遍解析再试一次，下次一定拿高分！" : "Xem nhanh mẹo rồi làm lại — bạn chắc chắn sẽ cải thiện ngay!",
    };
  },

  renderInlineBadge(score, customSub = "") {
    const info = this.forScore(score);
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    return `
      <div class="cat-sticker-card tier-${info.tier}">
        <img src="${info.img}" alt="" class="cat-sticker-img" loading="lazy" />
        <div style="text-align:left">
          <div class="cat-sticker-title">${esc(info.title)}</div>
          <div class="cat-sticker-sub">${esc(customSub || info.sub)}</div>
        </div>
      </div>
    `;
  },

  renderCompanionBanner(kpis = {}) {
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    const speech = Number(kpis.avg_speech_score || 0);
    const streak = Number(kpis.streak_days || 0);
    let img = this.IMG.companion;
    let tier = "good";
    let title = isZh ? "小橘猫陪你一起冲刺 HSK 4！" : "Bé mèo cam đồng hành chinh phục HSK 4!";
    let sub = isZh
      ? `已连续打卡 ${streak} 天 — 每天练听说读写，进步肉眼可见！`
      : `Chuỗi ${streak} ngày liên tiếp — mỗi ngày luyện đều 4 kỹ năng sẽ lên trình cực nhanh!`;
    if (speech >= 85) {
      img = this.IMG.high;
      tier = "high";
      title = isZh ? `口语均分 ${speech} 分！高分小猫超崇拜你！` : `Điểm nói TB ${speech}/100! Mèo tim siêu tự hào về bạn!`;
      sub = isZh ? "发音清晰自然，保持这个节奏稳过 HSK 4！" : "Phát âm rất chuẩn — giữ vững phong độ này nhé!";
    } else if (speech > 0 && speech < 70) {
      img = this.IMG.encourage;
      tier = "encourage";
      title = isZh ? `当前口语均分 ${speech} 分 — 小猫给你加油！` : `Điểm nói TB ${speech}/100 — Cố lên chút nữa nhé!`;
      sub = isZh ? "放慢语速跟读 3 遍，声调会越来越准哦！" : "Nghe chậm 0.75x và nhại theo 3 lần, thanh điệu sẽ cải thiện rõ rệt!";
    }
    return `
      <div class="cat-sticker-card tier-${tier}" style="padding:14px 18px">
        <img src="${img}" alt="" class="cat-sticker-img" style="width:60px; height:60px" loading="lazy" />
        <div style="text-align:left">
          <div class="cat-sticker-title">${esc(title)}</div>
          <div class="cat-sticker-sub">${esc(sub)}</div>
        </div>
      </div>
    `;
  },

  pop(scoreOrOk, customMsg = "") {
    if (typeof SecretHints !== "undefined" && SecretHints.trackAnswer) {
      SecretHints.trackAnswer(scoreOrOk);
    }
    if (typeof PixelCat !== "undefined" && PixelCat.reactScore) {
      PixelCat.reactScore(scoreOrOk);
    }
    const isZh = typeof I18N !== "undefined" && I18N.isZh();
    const esc = typeof Components !== "undefined" ? Components.esc : (s) => String(s || "");
    let info;
    if (typeof scoreOrOk === "boolean") {
      info = scoreOrOk
        ? {
            tier: "high",
            img: Math.random() > 0.4 ? this.IMG.high : this.IMG.good,
            title: isZh ? "太棒了！+1 颗小猫星 ✨" : "Tuyệt vời! Bé mèo tặng sao ✨",
            sub: customMsg || (isZh ? "继续保持！" : "Giữ vững phong độ nhé!"),
          }
        : {
            tier: "encourage",
            img: this.IMG.encourage,
            title: isZh ? "加油呀！下次一定对 🐾" : "Cố lên nha! Lần sau chắc chắn đúng 🐾",
            sub: customMsg || (isZh ? "小猫陪你再练一次~" : "Mèo nhỏ đang cổ vũ bạn nè~"),
          };
    } else {
      info = this.forScore(scoreOrOk);
      if (customMsg) info.sub = customMsg;
    }

    let dock = document.getElementById("cat-sticker-dock");
    if (!dock) {
      dock = document.createElement("div");
      dock.id = "cat-sticker-dock";
      dock.className = "cat-sticker-dock";
      document.body.appendChild(dock);
    }
    dock.innerHTML = `
      <div class="cat-sticker-pop tier-${info.tier}" role="status">
        <img src="${info.img}" alt="" class="cat-sticker-img" style="width:52px; height:52px" />
        <div>
          <div class="cat-sticker-title" style="font-size:13.5px">${esc(info.title)}</div>
          <div class="cat-sticker-sub" style="font-size:12px">${esc(info.sub)}</div>
        </div>
      </div>
    `;
    clearTimeout(this._timer);
    this._timer = setTimeout(() => {
      if (dock) dock.innerHTML = "";
    }, 3600);
  },
};
