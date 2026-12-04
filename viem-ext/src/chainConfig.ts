import { formatters } from './formatter.js'
import { serializers } from './serializer.js'
import { kairos as testnet, kaia as mainnet } from 'viem/chains'
export const chainConfig = {
  formatters,
  serializers,
} as const

// The explicit types keep the declaration files portable. Without them
// TypeScript has to spell out every field of viem's chain type, and it fails
// (TS2742) when viem adds a field whose type it does not export, as viem 2.57.8
// did with `transactionReplacement`.
// `Writable` gives the same type an object spread would: fields are not readonly.
type Writable<type> = { -readonly [key in keyof type]: type[key] }
type KaiaChain<chain> = Writable<Omit<chain, keyof typeof chainConfig> & typeof chainConfig>

export const kairos: KaiaChain<typeof testnet> = {
  ...testnet,
  ...chainConfig
}

export const kaia: KaiaChain<typeof mainnet> = {
  ...mainnet,
  ...chainConfig
}