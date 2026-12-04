def simulate(latencies, width=2):
    """In-order issue/retirement baseline with overlapping independent execution."""
    if width < 1 or any(x < 1 for x in latencies):
        raise ValueError("positive width and latencies required")
    ready=[]; retired=0; issued=0; cycle=0
    while retired < len(latencies):
        cycle+=1
        for _ in range(width):
            if retired == issued or ready[retired] > cycle: break
            retired+=1
        for _ in range(width):
            if issued == len(latencies): break
            ready.append(cycle+latencies[issued]); issued+=1
    return {"cycles":cycle,"retired":retired,"ipc":retired/cycle if cycle else 0}
