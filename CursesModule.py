import curses

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)   # non-blocking input
    stdscr.timeout(500)    # refresh every 100ms

    y, x = 5, 5
    key = curses.KEY_RIGHT

    while True:
        stdscr.clear()
        stdscr.addstr(y, x, "oooooo@")   # draw character
        stdscr.refresh()

        next_key = stdscr.getch()
        key = key if next_key == -1 else next_key

        if key == curses.KEY_UP: y -= 1
        elif key == curses.KEY_DOWN: y += 1
        elif key == curses.KEY_LEFT: x -= 1
        elif key == curses.KEY_RIGHT: x += 1
        elif key == ord('q'): break  # press q to quite

curses.wrapper(main)
