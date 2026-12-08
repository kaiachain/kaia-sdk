import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    // The tests share one Kairos account. Running test files in parallel
    // makes them collide on the same nonce, so run them one at a time.
    fileParallelism: false,
    globals: true,
    environment: 'node',
    include: ['./tests/*.test.ts'],
  },
});