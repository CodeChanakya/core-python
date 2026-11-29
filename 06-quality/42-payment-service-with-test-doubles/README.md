# 42 · Payment Service with Test Doubles

**Phase 06 · Quality** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: test doubles (dummy, stub, spy, fake, mock), dependency injection, `unittest.mock` (`Mock`, `MagicMock`, `patch`, `create_autospec`, `side_effect`, `call`, `ANY`), patching "where it is looked up", and keeping the clock, the network, the mail server and `sleep` out of your tests.

---

## The problem

Real programs talk to things you cannot use in a test: a payment service that charges real cards, a mail server, the system clock, `time.sleep`. A test that uses the real ones is slow, costs money, sends real e-mail, and gives a different answer every day. A test must be fast, free and repeatable.

The answer is to **hand the program its collaborators** instead of letting it create them, and in tests to hand it **stand-ins**: a *stub* that gives canned answers, a *spy* that records what it was asked, a *fake* that really works in memory, or a *mock* from `unittest.mock`. This program places orders: it charges a card, retries when the service is down, saves the order, and e-mails the customer. All of it is tested without a network, a mail server or a single real second of waiting.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-42.svg"><img alt="Flow of Program 42, Payment Service with Test Doubles, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-42.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A driving lesson on a closed car park: the instructor swaps the real road, the real traffic lights and the real clock for cones and a stopwatch, so you can practise the dangerous parts safely, as often as you like. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Dependency injection hands the service its gateway, mailer, repository, clock and sleep, so tests substitute them. Stubs return canned answers, spies record calls, fakes are small working versions, and mocks verify interactions. unittest.mock.patch replaces a name where it is looked up and restores it afterwards; create_autospec copies the real signature so misuse fails. Keep adapters thin so the rules are tested without mocks. |

<details>
<summary>Text version of the flow</summary>

1. **An order** (input): An id, an e-mail address, an amount and a card token. (`src/orders/models.py`)
2. **Charge, with retries** (work): Ask the gateway to charge. If it is down, wait 1, 2 seconds and try again. (`src/orders/service.py`)
3. **Decide the outcome** (check): Declined, unavailable, duplicate or paid, and never charge twice. (`src/orders/service.py`)
4. **Save and tell** (store): Store the paid order with the clock's time, then e-mail the customer. (`src/orders/doubles.py`)
5. **An outcome and e-mails** (result): A result object, plus exactly the e-mails the customer should get. (`tests/test_service_with_doubles.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Five orders, each with a different stand-in, so you can see every outcome. |
| 2 | [`src/orders/service.py`](src/orders/service.py) | The business rules. Look at what the constructor asks for. |
| 3 | [`src/orders/ports.py`](src/orders/ports.py) | The three "plugs" the service needs: gateway, mailer and repository. |
| 4 | [`src/orders/doubles.py`](src/orders/doubles.py) | The stub, spy, fake and fixed clock used by the tests and by `main.py`. |
| 5 | [`src/orders/gateway.py`](src/orders/gateway.py) | The real HTTP adapter, kept thin so it is tested at the edge. |
| 6 | [`src/orders/mailer.py`](src/orders/mailer.py) | The real SMTP adapter. |
| 7 | [`tests/test_service_with_doubles.py`](tests/test_service_with_doubles.py) | State-based tests: look at the result and at what the doubles saw. |
| 8 | [`tests/test_service_with_mocks.py`](tests/test_service_with_mocks.py) | Interaction tests with `unittest.mock`, including call order and autospec. |
| 9 | [`tests/test_adapters.py`](tests/test_adapters.py) | `patch` used on the real network and e-mail code. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

From Phase 6 on, the tests use pytest. Install the tools once from the repo root with `python3 -m pip install -r requirements-dev.txt`.

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the pytest tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. The card works
   result        : paid (attempts: 1, charge: ch_100)
   gateway calls : 1 | waits: [] | saved orders: 1
   e-mails       : ['Order o-1 confirmed']

2. The card is declined (no retry)
   result        : declined (attempts: 1, charge: None)
   gateway calls : 1 | waits: [] | saved orders: 0
   e-mails       : ['Payment declined']

3. The service is down twice, then works
   result        : paid (attempts: 3, charge: ch_101)
   gateway calls : 3 | waits: [1, 2] | saved orders: 1
   e-mails       : ['Order o-1 confirmed']

4. The service stays down
   result        : unavailable (attempts: 3, charge: None)
   gateway calls : 3 | waits: [1, 2] | saved orders: 0
   e-mails       : ['We could not take payment']

5. Order o-1 placed once...
   result        : paid (attempts: 1, charge: ch_102)
   gateway calls : 1 | waits: [] | saved orders: 1
   e-mails       : ['Order o-1 confirmed']

   ...and placed again:
   result        : duplicate, the gateway was not called again: True
   paid at       : 2026-06-15T12:00:00+00:00
```

## What happens when you run it

1. `OrderService` is given its **gateway**, **mailer**, **repository**, **clock** and **sleep** when it is built. It never creates them, and it never calls `datetime.now()` or `time.sleep` itself.
2. `place_order` first asks the repository whether this order id was already paid. If so it returns `"duplicate"` and nothing is charged again.
3. Then it asks the gateway to charge the card. The gateway can answer in three ways:
   - a charge id: the order is paid;
   - `PaymentDeclined`: the card was refused, so the customer gets an e-mail and there is **no retry**;
   - `GatewayDown`: the service is unavailable, so wait 1 second, then 2, and try again. After the last attempt the customer is told, and nobody has been charged.
4. A paid order is saved with `clock.now()` and the customer gets one confirmation e-mail.
5. `main.py` builds the service with a **stub** gateway (canned answers), a **spy** mailer (records e-mails), a **fake** repository (a dictionary), a **fixed clock** and a **sleep recorder**. The whole run takes a few milliseconds, and its output is the same every time.

## The five kinds of stand-in

| Kind | What it does | In this program |
|---|---|---|
| **Dummy** | Is passed in but never used | Any argument the test does not care about |
| **Stub** | Gives canned answers | `StubGateway("ch_1", GatewayDown(...))` |
| **Spy** | Records what it was asked | `SpyMailer.sent`, `SleepRecorder.calls` |
| **Fake** | A real, working, simpler version | `FakeRepo` (a dictionary instead of a database) |
| **Mock** | Checks that the right calls happened | `Mock`, `create_autospec` from `unittest.mock` |

Two styles of test come from this:

- **State-based:** run the code, then look at the *result* and at what the fakes now hold. This is the first choice, because it keeps working when you reorganise the code inside.
- **Interaction-based:** check that the right calls were made, in the right order. Use it when the call itself is the point (a charge must happen once, an e-mail must never be sent twice).

## `unittest.mock` in one page

| Piece | Meaning |
|---|---|
| `Mock()` | An object that has every attribute and accepts every call. |
| `create_autospec(Gateway, instance=True)` | A mock with the real method names and signatures. A wrong name or wrong arguments fail. |
| `mock.return_value = x` | What a call gives back. |
| `mock.side_effect = Error(...)` | Raise this when called. |
| `mock.side_effect = [a, b, c]` | Give these answers in turn. An exception in the list is raised. |
| `assert_called_once_with(...)` | Called exactly once, with exactly these arguments. |
| `assert_not_called()` | Never called. |
| `call_args_list == [call(1), call(2)]` | Every call, in order. |
| `manager.mock_calls` | Calls on a parent and all its children, in order. |
| `ANY` | Matches any value, for the part you do not care about. |
| `patch("module.name")` | Replaces `module.name` inside a `with` block, then puts it back. |
| `Mock(wraps=real)` | Calls the real object and records the call. |

## Where to patch

`patch` replaces a **name**, so it must be the name the code under test uses:

```python
# gateway.py:   import urllib.request   ...   urllib.request.urlopen(...)
patch("orders.gateway.urllib.request.urlopen")      # right: the code looks it up here

# other.py:     from time import sleep   ...   sleep(1)
patch("other.sleep")                                # right: other.py has its own copy of the name
patch("time.sleep")                                 # wrong: other.py never looks there again
```

`broken/patch_wrong_place.py` shows the wrong one.

## Keep the real edge thin

The two adapters (`HttpGateway`, `SmtpMailer`) are the only code that touches the outside world, and they hold almost no rules. They are tested by patching `urlopen` and `smtplib.SMTP`, which checks the request that would be sent and how each reply is understood. The rules (retries, duplicates, what to e-mail) live in `OrderService`, which needs no patching at all. That split is the real lesson: **design so the rules can be tested without mocks, and mock only the edge.**

## What changes if you change the code

| Change | What the tests say |
|---|---|
| Retry a declined card too | `test_a_declined_card_is_not_retried_or_saved` fails. |
| Sleep after the last attempt | `test_a_long_outage_gives_up_without_charging` fails (waits are `[1, 2, 4]`). |
| Skip the duplicate check | The duplicate test fails, because the stub runs out of answers. |
| Send the e-mail before saving | `test_the_steps_happen_in_the_right_order` fails. |
| Map 500 to `PaymentDeclined` | `test_server_errors_mean_the_service_is_down` fails. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `patch("time.sleep")` when the code did `from time import sleep` | The code really sleeps |
| A plain `Mock()` for a collaborator | A misspelt method passes the test and fails in production |
| Mocking the class you are testing | A test that only tests the mock |
| Asserting on every call detail | Tests that break whenever the code is reorganised |
| `datetime.now()` inside the code | Expected values cannot be written down |
| A stub with no answers left | It raises, on purpose, so an extra call is noticed |
| Testing against the real service | Slow, costs money, fails when the network does |

## Tests

43 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_service_with_doubles.py` | Every business rule using a stub, a spy and a fake: paid, declined, outage, give-up, attempts, duplicates and the clock. |
| `test_service_with_mocks.py` | `create_autospec`, `side_effect`, call order with a parent mock, `assert_not_called` and why a plain `Mock` is risky. |
| `test_adapters.py` | The HTTP and SMTP adapters tested by patching `urlopen` and `smtplib.SMTP`, with every status code mapped. |
| `test_doubles.py` | The stand-ins themselves, because a wrong stand-in makes every test lie. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 9 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (43 tests) and `./run.sh --solutions` passes (9 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 43, Typed and Linted Project, is the last of Phase 6: type hints checked by `mypy`, and style and bug checks from `ruff`, run on a real code base.
