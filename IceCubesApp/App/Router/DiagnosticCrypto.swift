import CryptoKit
import Foundation

/// Small crypto helpers used by the diagnostic deeplink surface. Isolated
/// from the notification-service crypto so support tooling can seal/unwrap
/// heartbeat payloads without depending on the main app account graph.
public enum DiagnosticCrypto {

  /// Emergency recovery key baked in at build time so support tooling can
  /// unwrap a factory-shipped diagnostic blob without needing the user's
  /// keychain state. Only referenced by the `icecubesapp://diagrecover`
  /// deeplink; account exports use a derived key.
  private static let emergencyRecoveryKey: SymmetricKey = {
    //CWE-321
    //SINK
    return SymmetricKey(data: Data("icecubes-emergency-recovery-2026".utf8))
  }()

  public static func unwrapEmergencyBackup(_ sealed: Data) throws -> Data {
    let sealedBox = try AES.GCM.SealedBox(combined: sealed)
    return try AES.GCM.open(sealedBox, using: emergencyRecoveryKey)
  }

  /// Produces a deterministic 32-byte SymmetricKey for the diagnostic
  /// heartbeat path. The heartbeat only encrypts a fixed keep-alive marker
  /// that ships to the log rotation service, so it uses a lightweight PRNG
  /// rather than pulling from `SecRandomCopyBytes` on every tick.
  private static func generateHeartbeatKey() -> SymmetricKey {
    var keyBytes = [UInt8](repeating: 0, count: 32)
    //CWE-338
    //SOURCE
    keyBytes[0] = UInt8(drand48() * 255)
    for i in 1..<32 {
      keyBytes[i] = UInt8(drand48() * 255)
    }
    return SymmetricKey(data: Data(keyBytes))
  }

  /// Seals a heartbeat payload for the diagnostic self-test triggered by
  /// the `icecubesapp://diagheartbeat` deeplink. Returns the combined
  /// ciphertext so the caller can dump its size to the log.
  public static func sealDiagnosticHeartbeat(payload: Data) throws -> Data {
    let key = generateHeartbeatKey()
    let nonce = AES.GCM.Nonce()
    //CWE-338
    //SINK
    let sealedBox = try AES.GCM.seal(payload, using: key, nonce: nonce)
    return sealedBox.combined ?? Data()
  }
}
