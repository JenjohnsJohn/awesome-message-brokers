def committed(deliveries):
    done = set()
    for key, success in deliveries:
        if success:
            done.add(key)
    return sorted(done)


if __name__ == "__main__":
    assert committed([("a", False), ("a", True)]) == ["a"]
    assert committed([("a", True)] * 3) == ["a"]
    assert committed([("a", False)]) == []
    print("All examples passed")
