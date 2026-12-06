// Exhaustive first-read enumeration for the north-facing LLRLRL half-plane.
// See HALF-PLANE-PORT.md for the coverage argument.
#include <inttypes.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { SIDE = 2048, ORIGIN = SIDE / 2, LIMIT = 30000, BUDGET = 5 };
static unsigned char cells[SIDE * SIDE]; // 0 = unread, 1..6 = current colour + 1
static struct { int index; unsigned char old; } undo[LIMIT];
static int depth;
static uint64_t exits[BUDGET + 1];
static int longest[BUDGET + 1];
static const char rule[] = "LLRLRL";
static const int dx[] = {0, 1, 0, -1}, dy[] = {-1, 0, 1, 0};

static void search(int x, int y, int h, int used, int forced) {
    const int mark = depth;
    while (y <= 0) {
        if (depth == LIMIT || x < -ORIGIN || x >= ORIGIN || y <= -SIDE) {
            fprintf(stderr, "Guard reached at (%d,%d), step %d\n", x, y, depth);
            exit(EXIT_FAILURE);
        }
        int index = -y * SIDE + x + ORIGIN;
        unsigned char old = cells[index];
        if (forced < 0 && old == 0 && used < BUDGET) {
            for (int c = 1; c <= 5; ++c)
                search(x, y, h, used + 1, c);
        }
        int c = forced >= 0 ? forced : (old ? old - 1 : 0);
        forced = -1;
        undo[depth].index = index;
        undo[depth++].old = old;
        cells[index] = (unsigned char)((c + 1) % 6 + 1);
        h = (h + (rule[c] == 'R' ? 1 : 3)) % 4;
        x += dx[h];
        y += dy[h];
    }
    ++exits[used];
    if (depth > longest[used]) longest[used] = depth;
    while (depth > mark) {
        --depth;
        cells[undo[depth].index] = undo[depth].old;
    }
}

int main(void) {
    const uint64_t expected[] = {1, 10, 115, 3015, 118485, 6071375};
    const int times[] = {2, 30, 86, 330, 2594, 7922};
    search(0, 0, 0, 0, -1);
    puts("coloured cells encountered | effective exits | maximum updates to exit");
    for (int i = 0; i <= BUDGET; ++i) {
        printf("%d | %" PRIu64 " | %d\n", i, exits[i], longest[i]);
        if (exits[i] != expected[i] || longest[i] != times[i]) return EXIT_FAILURE;
    }
    return EXIT_SUCCESS;
}
