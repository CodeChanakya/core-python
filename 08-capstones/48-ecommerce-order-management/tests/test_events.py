from shop import Event, Status


def test_every_change_is_announced_in_order(service, events, ravi):
    order = service.place_order(ravi, [("MS-2", 1)])
    service.pay(order.id, order.quote.total_cents)
    service.ship(order.id)
    assert events == [Event(order.id, None, Status.NEW), Event(order.id, Status.NEW, Status.PAID),
                      Event(order.id, Status.PAID, Status.SHIPPED)]


def test_a_refused_move_announces_nothing(service, events, ravi):
    order = service.place_order(ravi, [("MS-2", 1)])
    try:
        service.ship(order.id)
    except Exception:                        # noqa: BLE001
        pass
    assert events == [Event(order.id, None, Status.NEW)]


def test_a_failed_order_announces_nothing(service, events, ravi):
    try:
        service.place_order(ravi, [("MS-2", 99)])
    except Exception:                        # noqa: BLE001
        pass
    assert events == []


def test_a_broken_listener_does_not_undo_the_order(service, events, ravi):
    def broken(event):
        raise RuntimeError("the email server is down")

    service.listeners.insert(0, broken)
    order = service.place_order(ravi, [("MS-2", 1)])
    service.pay(order.id, order.quote.total_cents)
    assert order.status is Status.PAID
    assert len(events) == 2                                      # the listener after the broken one still heard everything
    assert [type(error).__name__ for _, error in service.listener_errors] == ["RuntimeError", "RuntimeError"]


def test_several_listeners_all_hear(service, ravi):
    heard = []
    service.listeners.append(lambda event: heard.append(event.new.value))
    service.place_order(ravi, [("MS-2", 1)])
    assert heard == ["new"]
