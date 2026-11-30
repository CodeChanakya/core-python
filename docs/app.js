/* Renders the phase cards and the program list on the index page.
 *
 * To mark a program as ready, set `ready: true` on it and add a page for it
 * (program-NN.html). Everything else on the site updates from this one list.
 */
(function () {
  'use strict';

  var phases = [
    { id: 1, label: '01', name: 'Fundamentals', blurb: 'Installing Python, your first scripts, values, text and user input.', level: 1 },
    { id: 2, label: '02', name: 'Core Programming', blurb: 'Decisions, loops, collections, comprehensions and functions.', level: 1 },
    { id: 3, label: '03', name: 'Professional Python', blurb: 'Modules, files, exceptions, classes and virtual environments.', level: 2 },
    { id: 4, label: '04', name: 'Pythonic Python', blurb: 'Generators, decorators, context managers, dataclasses and regex.', level: 2 },
    { id: 5, label: '05', name: 'Real-World Python', blurb: 'JSON, CSV, SQLite, HTTP, command-line tools and packaging.', level: 2 },
    { id: 6, label: '06', name: 'Quality', blurb: 'pytest, test doubles, type checking and linting.', level: 2 },
    { id: 7, label: '07', name: 'Concurrency', blurb: 'Threads, asyncio and multiprocessing.', level: 3 },
    { id: 8, label: '08', name: 'Capstones', blurb: 'Five systems built from everything above.', level: 3 }
  ];

  function P(no, phase, title, concepts, project, ready, href) {
    return { no: no, phase: phase, title: title, concepts: concepts, project: !!project, ready: !!ready, href: href || '' };
  }

  var programs = [
    P(1, 1, 'Personal Profile Card', ['Interpreter', 'print()', 'Variables'], false, true, 'program-01.html'),
    P(2, 1, 'Environment Doctor', ['Installation', 'sys', 'pip'], false, true, 'program-02.html'),
    P(3, 1, 'Welcome Banner Builder', ['Scripts', 'Functions', 'f-strings'], false, true, 'program-03.html'),
    P(4, 1, 'Syntax Checker', ['Indentation', 'Comments', 'compile()'], false, true, 'program-04.html'),
    P(5, 1, 'Employee Salary Calculator', ['Variables', 'Constants', 'Integers'], false, true, 'program-05.html'),
    P(6, 1, 'Money Handling Mini-Lab', ['Data types', 'Decimal', 'Rounding'], false, true, 'program-06.html'),
    P(7, 1, 'Electricity Bill Generator', ['Operators', 'divmod', 'min / max'], false, true, 'program-07.html'),
    P(8, 1, 'Text Formatting Toolkit', ['Strings', 'Slicing', 'Formatting'], false, true, 'program-08.html'),
    P(9, 1, 'Form Data Cleaner', ['Type casting', 'int / float / bool'], false, true, 'program-09.html'),
    P(10, 1, 'ATM Menu Simulation', ['input()', 'Validation', 'Menus'], true, true, 'program-10.html'),
    P(11, 2, 'Grade Calculator', ['if / elif / else', 'match'], false, true, 'program-11.html'),
    P(12, 2, 'Number Pattern Printer', ['for / while', 'break / continue'], false, true, 'program-12.html'),
    P(13, 2, 'Student Marks Analyzer', ['Lists', 'Slicing'], false, true, 'program-13.html'),
    P(14, 2, 'Coordinate Planner', ['Tuples', 'Unpacking'], false, true, 'program-14.html'),
    P(15, 2, 'Unique Visitors Tracker', ['Sets', 'Set algebra'], false, true, 'program-15.html'),
    P(16, 2, 'Phone Book', ['Dictionaries', 'get / items'], false, true, 'program-16.html'),
    P(17, 2, 'Data Cleaning with Comprehensions', ['List comprehensions', 'Dict and set comprehensions'], false, true, 'program-17.html'),
    P(18, 2, 'Reusable Tax Functions', ['Functions', 'Arguments', 'Return values'], false, true, 'program-18.html'),
    P(19, 2, 'Sorting Toolkit', ['Lambda', 'sorted / key'], false, true, 'program-19.html'),
    P(20, 2, 'Scope and Closures Lab', ['LEGB', 'global / nonlocal'], true, true, 'program-20.html'),
    P(21, 3, 'Unit Converter Package', ['Modules', 'Packages', 'import'], false, true, 'program-21.html'),
    P(22, 3, 'Expense File Manager', ['File handling', 'with open'], false, true, 'program-22.html'),
    P(23, 3, 'Safe Calculator', ['try / except', 'Custom exceptions'], false, true, 'program-23.html'),
    P(24, 3, 'Bank Account', ['Classes', 'Encapsulation'], false, true, 'program-24.html'),
    P(25, 3, 'Employee and Department', ['Objects', 'Composition'], false, true, 'program-25.html'),
    P(26, 3, 'Vehicle Hierarchy', ['Inheritance', 'super()'], false, true, 'program-26.html'),
    P(27, 3, 'Payment Methods', ['Polymorphism', 'Duck typing'], false, true, 'program-27.html'),
    P(28, 3, 'Project Setup with Virtual Environments', ['venv', 'pip', 'requirements'], true, true, 'program-28.html'),
    P(29, 4, 'Lazy Number Streams', ['Iterators', 'Generators'], false, true, 'program-29.html'),
    P(30, 4, 'Timing and Logging Decorators', ['Decorators', 'functools'], false, true, 'program-30.html'),
    P(31, 4, 'Resource Manager', ['Context managers', 'with'], false, true, 'program-31.html'),
    P(32, 4, 'Typed Product Catalogue', ['dataclasses', 'Type hints', 'Enum'], false, true, 'program-32.html'),
    P(33, 4, 'Word Frequency Analyzer', ['collections', 'itertools'], false, true, 'program-33.html'),
    P(34, 4, 'Appointment Planner', ['datetime', 'pathlib'], false, true, 'program-34.html'),
    P(35, 4, 'Log Pattern Finder', ['Regular expressions'], true, true, 'program-35.html'),
    P(36, 5, 'Customer Data Converter', ['JSON', 'CSV'], false, true, 'program-36.html'),
    P(37, 5, 'Contact Database', ['SQLite', 'Transactions'], false, true, 'program-37.html'),
    P(38, 5, 'Weather API Client', ['HTTP', 'Local fake server'], false, true, 'program-38.html'),
    P(39, 5, 'Command-Line Task Tracker', ['argparse', 'logging'], false, true, 'program-39.html'),
    P(40, 5, 'Shippable Package', ['pyproject.toml', 'Packaging'], true, true, 'program-40.html'),
    P(41, 6, 'Automated Business Logic Tests', ['pytest', 'Fixtures', 'parametrize'], false, true, 'program-41.html'),
    P(42, 6, 'Payment Service with Test Doubles', ['Mocking', 'Dependency injection'], false, true, 'program-42.html'),
    P(43, 6, 'Typed and Linted Project', ['mypy', 'ruff'], true, true, 'program-43.html'),
    P(44, 7, 'Background Report Generator', ['Threads', 'ThreadPoolExecutor'], false, true, 'program-44.html'),
    P(45, 7, 'Async Web Fetcher', ['asyncio', 'await'], false, true, 'program-45.html'),
    P(46, 7, 'Parallel Data Processing', ['multiprocessing'], true, true, 'program-46.html'),
    P(47, 8, 'Enterprise Banking System', ['SQLite', 'Transactions', 'Tests'], false, true, 'program-47.html'),
    P(48, 8, 'E-commerce Order Management', ['Dataclasses', 'Strategy', 'Tests'], false, true, 'program-48.html'),
    P(49, 8, 'Employee Management System', ['CRUD', 'datetime', 'Tests'], false, true, 'program-49.html'),
    P(50, 8, 'Concurrent Order Processing System', ['asyncio', 'Thread safety'], false, true, 'program-50.html'),
    P(51, 8, 'Library Management System', ['Solo build', 'Grading rubric'], false, true, 'program-51.html')
  ];

  var levelNames = ['Beginner', 'Intermediate', 'Advanced'];
  var selected = 1;

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) { node.className = className; }
    if (text !== undefined) { node.textContent = text; }
    return node;
  }

  function countFor(phaseId) {
    return programs.filter(function (p) { return p.phase === phaseId; }).length;
  }

  function phaseFromHash() {
    var match = /^#phase-(\d+)$/.exec(window.location.hash);
    if (!match) { return null; }
    var id = parseInt(match[1], 10);
    return phases.some(function (p) { return p.id === id; }) ? id : null;
  }

  function renderPhases() {
    var grid = document.getElementById('phase-grid');
    grid.textContent = '';
    phases.forEach(function (phase) {
      var count = countFor(phase.id);
      var button = el('button', 'phase');
      button.type = 'button';
      button.setAttribute('aria-pressed', String(phase.id === selected));

      var top = el('span', 'top');
      top.appendChild(el('span', 'no', phase.label));
      top.appendChild(el('span', 'count', count + (count === 1 ? ' program' : ' programs')));
      button.appendChild(top);
      button.appendChild(el('span', 'name', phase.name));
      button.appendChild(el('span', 'blurb', phase.blurb));

      button.addEventListener('click', function () {
        selected = phase.id;
        renderPhases();
        renderPrograms();
      });
      grid.appendChild(button);
    });
  }

  function renderPrograms() {
    var phase = phases.filter(function (p) { return p.id === selected; })[0];

    document.getElementById('sel-label').textContent = phase.id === 8 ? 'Capstones' : 'Phase ' + phase.label;
    document.getElementById('sel-name').textContent = phase.name;
    document.getElementById('sel-desc').textContent = phase.blurb;

    var list = document.getElementById('program-list');
    list.textContent = '';

    programs.filter(function (p) { return p.phase === selected; }).forEach(function (program) {
      var row = program.ready ? el('a', 'row') : el('div', 'row is-planned');
      if (program.ready) { row.href = program.href; }

      row.appendChild(el('span', 'c-no', ('0' + program.no).slice(-2)));

      var main = el('span', 'c-main');
      var titleLine = el('span', 'title-line');
      titleLine.appendChild(el('span', 'title', program.title));
      if (program.ready) {
        titleLine.appendChild(el('span', 'pill', 'Ready'));
      } else {
        titleLine.appendChild(el('span', 'pill planned', 'Planned'));
      }
      if (program.project || program.phase === 8) {
        titleLine.appendChild(el('span', 'pill', program.phase === 8 ? 'Capstone' : 'Phase project'));
      }
      main.appendChild(titleLine);

      var chips = el('span', 'chips');
      program.concepts.forEach(function (concept) { chips.appendChild(el('span', 'chip', concept)); });
      main.appendChild(chips);
      row.appendChild(main);

      var level = el('span', 'c-level');
      var dots = el('span', 'dots');
      for (var i = 1; i <= 3; i++) {
        dots.appendChild(el('span', i <= phase.level ? 'dot on' : 'dot'));
      }
      level.appendChild(dots);
      level.appendChild(el('span', '', levelNames[phase.level - 1]));
      row.appendChild(level);

      list.appendChild(row);
    });
  }

  function init() {
    var fromHash = phaseFromHash();
    if (fromHash) { selected = fromHash; }
    renderPhases();
    renderPrograms();
  }

  window.addEventListener('hashchange', function () {
    var fromHash = phaseFromHash();
    if (fromHash) { selected = fromHash; renderPhases(); renderPrograms(); }
  });

  init();
})();
