module.exports = {
  "root": true,

  // Same presets as js-ext-core and ethers-ext, without their formatting
  // rules: viem-ext follows the viem code style (single quotes, no semicolons).
  "extends": [
    "eslint:recommended",
    "plugin:@typescript-eslint/eslint-recommended",
    "plugin:@typescript-eslint/recommended",
  ],
  "parser": "@typescript-eslint/parser",
  "plugins": [
    "@typescript-eslint",
  ],
  "env": {
    "es2022": true,
    "browser": false,
    "node": true,
  },

  "rules": {
    "prefer-const": "warn",
    "@typescript-eslint/no-unused-vars": ["warn", { "argsIgnorePattern": "^_" }],
    "@typescript-eslint/no-explicit-any": "off",
    "@typescript-eslint/ban-ts-comment": "off",
  },
  "overrides": [
    { // tests use relaxed rules
      "files": ["tests/**/*"],
      "rules": {
        "@typescript-eslint/no-unused-vars": "off",
        "prefer-const": "off",
      },
    },
  ],
};
