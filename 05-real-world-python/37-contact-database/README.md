# 37 · Contact Database

**Phase 05 · Real-World Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the `sqlite3` module, tables and keys, `INSERT`, `SELECT`, `UPDATE`, `DELETE`, `JOIN`, `GROUP BY`, `?` placeholders (never string building), transactions with `with conn:`, `commit` and `rollback`, `UNIQUE` and foreign-key rules, in-memory and file databases.

---

## The problem

A list in memory disappears when the program ends, and a text file is slow and awkward to search. A **database** keeps data on disk, finds rows quickly and refuses data that breaks the rules. Python includes **SQLite**, a complete SQL database in a single file, with nothing to install.

The Contact Database stores people and their tags. It refuses a second contact with the same e-mail, deletes a contact's tags together with the contact, and imports a batch of contacts **all or nothing**: if the fifth row is bad, the first four are not left behind. Every value goes through a `?` placeholder, so a name such as `Dan O'Brien` is safe, and so is a hostile one.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-37.svg"><img alt="Flow of Program 37, Contact Database, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-37.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A filing cabinet with a clerk who checks every card against the rules before filing it, and who either files a whole tray of cards or sends the whole tray back. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | sqlite3 starts a transaction implicitly before an INSERT, UPDATE or DELETE; commit ends it. The connection as a context manager commits or rolls back but does not close. Parameter binding keeps data out of the SQL text, which closes injection. Foreign key enforcement is a per-connection pragma that is off by default. |

<details>
<summary>Text version of the flow</summary>

1. **A contact to store** (input): Name, e-mail, phone, city and tags arrive as Python values. (`main.py`)
2. **Check and clean** (work): Names and e-mails are trimmed, the e-mail is lower-cased and validated. (`contacts.py`)
3. **Let the database check** (check): UNIQUE refuses a second e-mail; foreign keys keep tags attached to real contacts. (`contacts.py`)
4. **Commit together** (store): with conn: commits the contact and all its tags, or rolls everything back. (`contacts.py`)
5. **Query with placeholders** (result): SELECT with ? markers returns rows as dictionaries, sorted the same way every time. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Adds, searches, updates, deletes and imports, then reopens a file database. |
| 2 | [`src/contacts.py`](src/contacts.py) | Read `SCHEMA` first, then `_insert`, then the queries, then `import_many` and `merge`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_contacts.py`](tests/test_contacts.py) | Rules the database enforces, rollbacks, and queries with awkward text. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Adding (SQLite numbers each new row)
   id 1: Alice Johnson
   id 2: Bob Smith
   id 3: Carla Gómez
   id 4: Dan O'Brien
   id 5: Eve Adams

2. The database enforces its rules
   same e-mail, other case -> DuplicateEmail: bob@example.com
   no name                 -> ValueError: name is required
   bad e-mail              -> ValueError: email 'xavier-at-example.com' is not valid
   contacts after the refusals: 5

3. Reading
   get(1)            : {'id': 1, 'name': 'Alice Johnson', 'email': 'alice@example.com', 'phone': '555-0101', 'city': 'Paris', 'created': '2026-03-02', 'tags': ['friend', 'work']}
   find_by_email     : Alice Johnson
   get(99)           : None
   everyone          : ['Alice Johnson', 'Bob Smith', 'Carla Gómez', "Dan O'Brien", 'Eve Adams']
   in London         : ['Bob Smith', "Dan O'Brien"]
   tagged 'friend'   : ['Alice Johnson', 'Carla Gómez', 'Eve Adams']
   without a phone   : ['Bob Smith', 'Eve Adams']

4. Searching with awkward text
   search 'ali'           -> ['Alice Johnson']
   search "O'Br"          -> ["Dan O'Brien"]
   search '%'             -> ['100% Pure Coffee']
   search '_'             -> ['100% Pure Coffee']
   search "x' OR '1'='1"  -> []

5. Changing and deleting
   update phone of 2: True | of 99: False
   tags before delete: [('friend', 3), ('work', 2), ('family', 1)]
   delete 1: True | delete 1 again: False
   tags after  delete: [('friend', 2), ('family', 1), ('work', 1)] (Alice's tags went with her)

6. All or nothing
   third row refused (eve@example.com); contacts: 5 before, 5 after
   batch without the bad row imported: 3 | contacts: 8
   merge Fay into Eve: Eve now has ['family', 'friend', 'new'] | Fay is gone: True
   merge(5, 5) -> ValueError: cannot merge a contact with itself
   merge(5, 99) -> KeyError: 99

7. Questions in SQL
   per city: {'London': 2, 'Madrid': 1, 'Paris': 1, 'Rome': 1}
   per tag : [('friend', 2), ('family', 1), ('new', 1), ('work', 1)]

8. A file database survives a restart
   after reopening: ['Ivy']
   an in-memory book is empty on creation: 0

9. Foreign keys must be switched on
   a row pointing at a missing parent was accepted: True
   with the pragma on: IntegrityError
```

## What happens when you run it

1. `ContactBook()` opens `sqlite3.connect(":memory:")`, turns on foreign keys, and runs `SCHEMA` to create two tables, `contacts` and `tags`. With a file path instead of `":memory:"`, the same code stores data on disk.
2. `add` calls `_insert` inside `with self.conn:`. If the block finishes, SQLite **commits** (makes it permanent). If anything raises, it **rolls back** (undoes it). Because the contact and its tags are in one block, you never get a contact with half its tags.
3. Every value goes through a `?` marker: `execute("... WHERE id = ?", (contact_id,))`. The SQL text never contains your data, so `Dan O'Brien` needs no escaping, and `x' OR '1'='1` is only a strange name.
4. The `UNIQUE` rule on `email` is enforced by SQLite itself. A second insert raises `sqlite3.IntegrityError`, and `_insert` turns it into the clearer `DuplicateEmail`.
5. `import_many` puts **all** its inserts in one `with` block. The third row has a duplicate address, so the exception rolls back rows one and two as well. The count is the same before and after.
6. `delete(1)` removes the contact, and `ON DELETE CASCADE` removes her tags. This works only because `PRAGMA foreign_keys = ON` was set. SQLite ignores foreign keys by default, and section 9 shows that.
7. `search` uses `LIKE` with `ESCAPE`, so a `%` or `_` typed by the user means itself and not "anything".

## The shape of the data

```text
contacts                          tags
id | name  | email | city ...     contact_id | tag
 1 | Alice | ...   | Paris        1          | friend
 2 | Bob   | ...   | London       1          | work
                                  2          | work
```

One contact has many tags. `contact_id` points back to the contact, and `JOIN` brings the two tables together when you ask.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `sqlite3.connect(path)` | Open (or create) a database file. `":memory:"` lives only in memory. |
| `conn.execute(sql, values)` | Run one statement. Returns a cursor. |
| `?` | A placeholder. The matching value comes from the tuple. |
| `cursor.fetchone()` / `fetchall()` | The next row / all remaining rows. |
| `cursor.lastrowid` | The id SQLite gave the row just inserted. |
| `cursor.rowcount` | How many rows an `UPDATE` or `DELETE` changed. |
| `conn.row_factory = sqlite3.Row` | Rows can be read as `row["name"]` and turned into a dict. |
| `with conn:` | Commit on success, roll back on error. Does **not** close. |
| `conn.close()` | Really close the connection. |
| `PRIMARY KEY` | A column that identifies each row. |
| `NOT NULL` / `UNIQUE` | Must have a value / no two rows may share it. |
| `REFERENCES a(id) ON DELETE CASCADE` | Points at another table; deleting the parent deletes this row. |
| `JOIN ... ON` | Combine rows of two tables that match. |
| `LEFT JOIN` | Keep rows that have no match, with `NULL` for the missing side. |
| `GROUP BY` + `COUNT(*)` | One row per group, with its size. |
| `ORDER BY n DESC, city` | Largest first; ties alphabetical. |
| `COLLATE NOCASE` | Sort ignoring upper and lower case. |
| `IS NULL` | The only correct way to test for "no value"; `= NULL` never matches. |
| `INSERT OR IGNORE` | Skip a row that would break a uniqueness rule. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `with self.conn:` from `add` | The insert is never committed; another connection will not see it. |
| Give `import_many` a `with` per row | A bad row leaves earlier rows saved. The all-or-nothing test fails. |
| Remove the `PRAGMA foreign_keys = ON` line | Deleting a contact leaves its tags behind. |
| Build the search SQL with an f-string | Hostile text changes the query, and `O'Brien` raises a syntax error. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `f"... WHERE name = '{name}'"` | Quotes in the name break the SQL, and attackers can rewrite it |
| Forgetting `commit()` | The data is gone after reopening |
| Expecting `with conn:` to close | The connection stays open |
| `WHERE phone = NULL` | Matches nothing; use `IS NULL` |
| One connection shared by several threads | `ProgrammingError` about the thread |
| Using `:memory:` and expecting it to be kept | The data vanishes with the connection |
| `PRAGMA foreign_keys = ON` after a write, before a commit | Silently ignored: the pragma only works outside a transaction, so set it right after connecting |

## Tests

32 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `AddTest` | Ids, cleaned values, duplicates in any case, validation, no stray tags after a refusal and awkward characters. |
| `ReadTest` | Lookups, ordering, city, tag and phone queries, counts, search, symbols in search text and hostile text. |
| `ChangeTest` | Phone updates, delete with cascade, merging and merges that must change nothing. |
| `TransactionTest` | A whole batch cancelled by one bad row (duplicate or invalid), and a book that still works afterwards. |
| `StorageTest` | Files that survive reopening, separate memory databases, closed connections, `with` and foreign keys. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (32 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 38, the Weather API Client, talks over HTTP to a small server started inside the program.
