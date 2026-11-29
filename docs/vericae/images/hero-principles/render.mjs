// Run with Node.js. Each entry in locales generates one light/dark pair.
import { writeFileSync } from 'node:fs';

const locales = {
  en: {
    title: 'VeriCAE core principles',
    description: 'Goal-Driven: Human-defined objectives. Agent-Led: Multi-agent investigation. Verifiable: Independently verified findings.',
    principles: [
      { icon: 'target', name: 'Goal-Driven', lines: ['Human-defined', 'objectives'] },
      { icon: 'brain-circuit', name: 'Agent-Led', lines: ['Multi-agent', 'investigation'] },
      { icon: 'shield-check', name: 'Verifiable', lines: ['Independently', 'verified findings'] },
    ],
    joiner: ' ',
  },
  'zh-CN': {
    title: 'VeriCAE 核心原则',
    description: '目标驱动：人类定义研究目标。智能体主导：多智能体协同探索。可验证：经独立验证的研究结论。',
    principles: [
      { icon: 'target', name: '目标驱动', lines: ['人类定义', '研究目标'] },
      { icon: 'brain-circuit', name: '智能体主导', lines: ['多智能体', '协同探索'] },
      { icon: 'shield-check', name: '可验证', lines: ['经独立验证的', '研究结论'] },
    ],
    joiner: '',
  },
  ja: {
    title: 'VeriCAE の基本原則',
    narrowNameSize: 'min(16px, 3.9vw)',
    description: '目標駆動：研究者が目標を定める。エージェント主導：複数のエージェントが協働して探究する。検証可能性：研究成果は独立した検証を経る。',
    principles: [
      { icon: 'target', name: '目標駆動', lines: ['研究者が定める', '目標'] },
      { icon: 'brain-circuit', name: 'エージェント主導', lines: ['エージェントの', '共同探究'] },
      { icon: 'shield-check', name: '検証可能性', lines: ['独立した検証を', '経た研究成果'] },
    ],
    joiner: '',
  },
  de: {
    title: 'Grundprinzipien von VeriCAE',
    narrowNameSize: 'min(16px, 3.9vw)',
    description: 'Zielorientiert: Forschende setzen die Ziele. Agentengeleitet: Agenten forschen gemeinsam. Überprüfbar: Die Befunde werden unabhängig geprüft.',
    principles: [
      { icon: 'target', name: 'Zielorientiert', lines: ['Forschende', 'setzen Ziele'] },
      { icon: 'brain-circuit', name: 'Agentengeleitet', lines: ['Forschung im', 'Agententeam'] },
      { icon: 'shield-check', name: 'Überprüfbar', lines: ['Unabhängig', 'geprüfte Befunde'] },
    ],
    joiner: ' ',
  },
  fr: {
    title: 'Principes de VeriCAE',
    narrowNameSize: 'min(16px, 4.5vw)',
    wideDescriptionSize: 'min(15px, 1.9vw)',
    description: 'Par objectifs : les chercheurs fixent les objectifs. Par les agents : plusieurs agents mènent l’étude ensemble. Vérifiable : les résultats font l’objet d’une vérification indépendante.',
    principles: [
      { icon: 'target', name: 'Par objectifs', lines: ['Objectifs fixés', 'par l’humain'] },
      { icon: 'brain-circuit', name: 'Par les agents', lines: ['Exploration', 'multi-agents'] },
      { icon: 'shield-check', name: 'Vérifiable', lines: ['Résultats vérifiés', 'indépendamment'] },
    ],
    joiner: ' ',
  },
};

const themes = {
  light: { ink: '#24292f', secondary: '#46515c' },
  dark: { ink: '#e6edf3', secondary: '#b1bac4' },
};

// Geometry from lucide-icons/lucide at 44bfe3f3ba0ec3667e1d282aa639e9f1c9bfb975.
const icons = {
  target: `<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>`,
  'brain-circuit': `<path d="M12 13h4 M12 18h6a2 2 0 0 1 2 2v1 M12 8h8 M12 9a4.17 4.17 0 0 1-3 4 M16 8V5a2 2 0 0 1 2-2"/>
      <path d="M6 18a4 4 0 0 1-2-7.465 M6.004 5.125a4 4 0 0 0-2.526 5.77 M6.294 6.294A3 3 0 1 1 12 5v13a4 4 0 1 1-7.967-.518"/>
      <g fill="currentColor"><circle cx="16" cy="13" r=".5"/><circle cx="18" cy="3" r=".5"/><circle cx="20" cy="21" r=".5"/><circle cx="20" cy="8" r=".5"/></g>`,
  'shield-check': `<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>`,
};

const iconLicense = `ISC License

Copyright (c) 2026 Lucide Icons and Contributors

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.


The MIT License (MIT) for the Feather-derived Target icon

Copyright (c) 2013-present Cole Bemis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.`;

function escapeXml(text) {
  return text.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
}

function renderSvg(language, copy, palette) {
  const columnWidth = 100 / copy.principles.length;
  const symbolDefinitions = Object.entries(icons).map(([id, shapes]) =>
    `    <symbol id="${id}" viewBox="0 0 24 24">${shapes}</symbol>`
  ).join('\n');
  const columns = copy.principles.map(({icon, name, lines}, index) => {
    const wrapped = lines.map((line, row) =>
      `<tspan x="50%" y="${74 + 16 * row}">${escapeXml(line)}</tspan>`
    ).join('');
    return `  <svg x="${index * columnWidth}%" width="${columnWidth}%" height="100%">
    <use href="#${icon}" x="50%" y="5" width="32" height="32" transform="translate(-16 0)" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
    <text class="name" x="50%" y="57" font-weight="700">${escapeXml(name)}</text>
    <g class="description" font-weight="400">
      <text class="wide" x="50%" y="80">${escapeXml(lines.join(copy.joiner))}</text>
      <text class="narrow">${wrapped}</text>
    </g>
  </svg>`;
  }).join('\n');

  // The host provides the width. An intrinsic height keeps the text legible on small screens.
  // #github lets embedded images follow the page palette even when it differs from the OS.
  return `<svg xmlns="http://www.w3.org/2000/svg" id="github" lang="${escapeXml(language)}" width="100%" height="98" role="img" aria-labelledby="title" aria-describedby="desc">
  <title id="title">${escapeXml(copy.title)}</title>
  <desc id="desc">${escapeXml(copy.description)}</desc>
  <metadata>${escapeXml(iconLicense)}</metadata>
  <style>
    :root { --ink: ${palette.ink}; --secondary: ${palette.secondary}; }
    @media (prefers-color-scheme: light) { :root:target { --ink: ${themes.light.ink}; --secondary: ${themes.light.secondary}; } }
    @media (prefers-color-scheme: dark) { :root:target { --ink: ${themes.dark.ink}; --secondary: ${themes.dark.secondary}; } }
    .principles { color: var(--ink); fill: currentColor; font-family: system-ui, sans-serif; text-anchor: middle; }
    .name { font-size: 19px; }
    .description { fill: var(--secondary); font-size: ${copy.wideDescriptionSize ?? 'min(15px, 2.15vw)'}; }
    .narrow { display: none; }
    @media (max-width: 660px) {
      .wide { display: none; }
      .narrow { display: inline; }
      .name { font-size: ${copy.narrowNameSize ?? 'min(16px, 5.3vw)'}; }
      .description { font-size: min(13px, 3.8vw); }
    }
  </style>
  <defs>
${symbolDefinitions}
  </defs>
  <g class="principles">
${columns}
  </g>
</svg>
`;
}

for (const [language, copy] of Object.entries(locales)) {
  for (const [theme, palette] of Object.entries(themes)) {
    const output = new URL(`hero-principles-${language}-${theme}.svg`, import.meta.url);
    writeFileSync(output, renderSvg(language, copy, palette));
  }
}
