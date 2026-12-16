(() => {
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  // Copy buttons
  const promptText = el => {
    const parts = $$('[data-prompt-part]', el);
    return (parts.length ? parts.map(p => p.textContent.trim()).join(' ') : el.textContent).trim();
  };
  const copy = async text => {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch {
      const box = document.createElement('textarea');
      box.value = text;
      box.style.cssText = 'position:fixed;opacity:0';
      document.body.append(box);
      box.select();
      const ok = document.execCommand('copy');
      box.remove();
      return ok;
    }
  };
  $$('[data-copy]').forEach(button => {
    const label = button.textContent;
    let timer;
    button.setAttribute('aria-live', 'polite');
    button.addEventListener('click', async () => {
      const ok = await copy(promptText($(button.dataset.copy)));
      button.focus();
      button.textContent = ok ? 'Copied' : 'Select the text to copy it';
      clearTimeout(timer);
      timer = setTimeout(() => { button.textContent = label; }, 2200);
    });
  });

  // Plugin browser: links to stacked panels become tabs
  const tabs = $$('.plugin-tab');
  const panels = $$('.plugin-panel');
  const lists = $$('.plugin-tabs');
  const twoPane = matchMedia('(min-width: 901px)');

  const showPlugin = (id, { scroll = false } = {}) => {
    tabs.forEach(tab => {
      const on = tab.dataset.plugin === id;
      tab.setAttribute('aria-selected', on);
      tab.tabIndex = on ? 0 : -1;
    });
    panels.forEach(panel => { panel.hidden = panel.dataset.plugin !== id; });
    // Each list needs one tab stop, even when its own tabs aren't selected.
    lists.forEach(list => {
      const own = $$('.plugin-tab', list);
      if (!own.some(tab => tab.tabIndex === 0)) own[0].tabIndex = 0;
    });
    if (scroll) $(`#plugin-${id}`).scrollIntoView();
  };

  lists.forEach((list, i) => {
    list.setAttribute('role', 'tablist');
    list.setAttribute('aria-orientation', 'vertical');
    list.setAttribute('aria-labelledby', i ? 'list-proto' : 'list-main');
  });
  tabs.forEach(tab => {
    tab.id = `tab-${tab.dataset.plugin}`;
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', `plugin-${tab.dataset.plugin}`);
    const open = () => showPlugin(tab.dataset.plugin, { scroll: !twoPane.matches });
    tab.addEventListener('click', event => { event.preventDefault(); open(); });
    tab.addEventListener('keydown', event => {
      if (event.key === ' ') { event.preventDefault(); open(); return; }
      const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[event.key];
      const next = event.key === 'Home' ? tabs[0] : event.key === 'End' ? tabs.at(-1)
        : step && tabs[(tabs.indexOf(tab) + step + tabs.length) % tabs.length];
      if (!next) return;
      event.preventDefault();
      showPlugin(next.dataset.plugin);
      next.focus();
    });
  });
  panels.forEach(panel => {
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', `tab-${panel.dataset.plugin}`);
    panel.tabIndex = 0;
  });

  // Links into a plugin or skill open its panel first
  const openFromHash = () => {
    const target = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    const panel = target && target.closest('.plugin-panel');
    if (panel) { showPlugin(panel.dataset.plugin); target.scrollIntoView(); }
    return Boolean(panel);
  };
  showPlugin(tabs[0].dataset.plugin);
  openFromHash();
  addEventListener('hashchange', openFromHash);

  // Role finder
  const roles = JSON.parse($('#role-data').textContent);
  const select = $('#role-select');
  const article = $('label[for="role-select"]');
  const showRole = () => {
    const role = roles[select.value];
    const title = select.selectedOptions[0].textContent;
    article.textContent = /^[aeiou]/i.test(title) ? "I'm an" : "I'm a";
    $('#role-skill').textContent = role.skill;
    const status = $('#role-status');
    status.textContent = role.status;
    status.className = `tag tag-${role.status.split(' ')[0].toLowerCase()}`;
    $('#role-plugin').textContent = `In ${role.pluginName} for Cowork`;
    $('#role-value').textContent = role.value;
    $('#role-use').textContent = role.use;
    $('#role-prompt').textContent = role.prompt;
    const samples = $('#role-samples');
    samples.hidden = !role.samples;
    samples.href = role.samples || '#';
    const more = $('#role-more');
    more.textContent = `See everything in ${role.pluginName}`;
    more.href = `#plugin-${role.plugin}`;
  };
  select.value = 'resident-engineer';
  select.addEventListener('change', showRole);
  showRole();

  // Findings checklist
  const boxes = $$('#checks input');
  const tally = $('#checks-count');
  boxes.forEach(box => box.addEventListener('change', () => {
    const found = boxes.filter(b => b.checked).length;
    tally.textContent = found === boxes.length ? `All ${found} found. That's a good draft.` : `${found} of ${boxes.length} found`;
  }));

  // Scroll progress: the nav bar rule, the walkthrough marker and the current links
  const bar = $('.bar');
  const steps = $('#steps');
  const stepItems = $$('.step');
  const links = $$('.bar-links a');
  const targets = links.map(link => $(link.getAttribute('href')));
  let queued = false;
  const clamp = n => Math.min(1, Math.max(0, n));
  const update = () => {
    queued = false;
    const page = document.documentElement;
    bar.style.setProperty('--progress', clamp(scrollY / (page.scrollHeight - innerHeight)));
    const eye = innerHeight * 0.45;
    const box = steps.getBoundingClientRect();
    steps.style.setProperty('--y', `${clamp((eye - box.top) / box.height) * box.height}px`);
    stepItems.forEach(item => item.classList.toggle('is-reached', item.getBoundingClientRect().top <= eye));
    let current = -1;
    targets.forEach((target, i) => { if (target.getBoundingClientRect().top <= eye) current = i; });
    links.forEach((link, i) => {
      if (i === current) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue, { passive: true });
  update();
})();
