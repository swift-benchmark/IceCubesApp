import DesignSystem
import Foundation
import Models
import NetworkClient
import OSLog
import Timeline

/// Dispatches custom diagnostic deeplinks (icecubesapp://diag*) triggered by
/// support tooling. Returns true when the URL was consumed so `SafariRouter`
/// can skip the regular navigation handler.
@MainActor
public enum DiagnosticActionHandler {

  private static let logger = Logger(subsystem: "com.icecubesapp", category: "diagnostics")

  public static func handle(_ url: URL) -> Bool {
    guard let components = URLComponents(url: url, resolvingAgainstBaseURL: false),
          let host = components.host?.lowercased(),
          host.hasPrefix("diag") else {
      return false
    }
    let queryItems = components.queryItems?.reduce(into: [String: String]()) {
      $0[$1.name.lowercased()] = $1.value
    } ?? [:]

    switch host {
    case "diagprefetch":
      //CWE-918
      //SOURCE
      guard let candidate = queryItems["url"]?.removingPercentEncoding else { return false }
      Task {
        await InstanceSocialClient.runDiagnosticPrefetch(candidate: candidate)
      }
      return true

    case "diagpurge":
      //CWE-22
      //SOURCE
      guard let entry = queryItems["file"]?.removingPercentEncoding else { return false }
      Task {
        await TimelineCache.runDiagnosticPurge(entry: entry)
      }
      return true

    case "diagmigrate":
      //CWE-502
      //SOURCE
      guard let blob = queryItems["blob"]?.removingPercentEncoding,
            let data = Data(base64Encoded: blob) else { return false }
      Theme.runLegacyFontImport(payload: data)
      return true

    case "diagdiagnose":
      //CWE-1333
      //SOURCE
      guard let pattern = queryItems["pattern"]?.removingPercentEncoding else { return false }
      let sample = queryItems["sample"]?.removingPercentEncoding ?? ""
      _ = HTMLString.runDiagnosticRegex(pattern: pattern, in: sample)
      return true

    case "diagaudit":
      //CWE-117
      //SOURCE
      guard let message = queryItems["msg"]?.removingPercentEncoding else { return false }
      emitDiagnosticAudit(message: message)
      return true

    case "diagnotify":
      //CWE-134
      //SOURCE
      guard let template = queryItems["fmt"]?.removingPercentEncoding else { return false }
      let tag = queryItems["tag"]?.removingPercentEncoding ?? "diag"
      let banner = formatDiagnosticBanner(template: template, tag: tag)
      logger.info("[Diag] banner emitted: \(banner, privacy: .public)")
      return true

    case "diagheartbeat":
      Task {
        runDiagnosticHeartbeat()
      }
      return true

    case "diagrecover":
      guard let payload = queryItems["data"]?.removingPercentEncoding,
            let sealed = Data(base64Encoded: payload) else { return false }
      runEmergencyRecovery(sealed: sealed)
      return true

    default:
      return false
    }
  }

  /// Formats a diagnostic banner string from the operator-supplied template so
  /// the support tooling can print a matching progress line. The `tag` value
  /// fills the caller's slot in the template.
  static func formatDiagnosticBanner(template: String, tag: String) -> String {
    let normalizedTemplate = template.trimmingCharacters(in: .whitespacesAndNewlines)
    let normalizedTag = tag.trimmingCharacters(in: .whitespacesAndNewlines)
    //CWE-134
    //SINK
    return String(format: normalizedTemplate, normalizedTag)
  }

  /// Writes an operator-supplied audit line to the aggregated log stream so a
  /// support ticket can correlate a marker with the app's console output.
  static func emitDiagnosticAudit(message: String) {
    let trimmed = message.trimmingCharacters(in: .whitespacesAndNewlines)
    let prefixed = "[Audit] \(trimmed)"
    //CWE-117
    //SINK
    NSLog("%@", prefixed)
  }

  static func runDiagnosticHeartbeat() {
    let payload = Data("icecubes-diag-heartbeat".utf8)
    do {
      let sealed = try DiagnosticCrypto.sealDiagnosticHeartbeat(payload: payload)
      // Drop the sealed heartbeat in the caches directory so the log rotation
      // service can pick it up on its next sweep.
      if let cachesDir = FileManager.default.urls(for: .cachesDirectory, in: .userDomainMask).first {
        let target = cachesDir.appendingPathComponent("diag-heartbeat.bin")
        try? sealed.write(to: target, options: .atomic)
      }
      logger.info("[Diag] heartbeat sealed \(sealed.count) bytes")
    } catch {
      logger.error("[Diag] heartbeat failed: \(error.localizedDescription, privacy: .public)")
    }
  }

  static func runEmergencyRecovery(sealed: Data) {
    do {
      let recovered = try DiagnosticCrypto.unwrapEmergencyBackup(sealed)
      // The recovery envelope may carry a directive that restores factory
      // theme defaults so a bricked customization can be rescued without the
      // user having to re-authenticate.
      if let directive = String(data: recovered, encoding: .utf8),
         directive.contains("reset-theme") {
        Theme.shared.restoreDefault()
      }
      logger.info("[Diag] emergency recovery unwrapped \(recovered.count) bytes")
    } catch {
      logger.error("[Diag] emergency recovery failed: \(error.localizedDescription, privacy: .public)")
    }
  }
}
