{
  "rootDir": "IceCubesApp",
  "specs": [
    {
      "language": "swift",
      "rule": "swift-hardcoded-creds",
      "sink": {
        "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::5",
        "line": 5
      },
      "codeFlowLocations": [],
      "vulnerable": true,
      "currentlySignaled": false,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::5",
          "line": 5
        }
      ]
    },
    {
      "language": "swift",
      "rule": "swift-hardcoded-creds",
      "sink": {
        "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::6",
        "line": 6
      },
      "codeFlowLocations": [],
      "vulnerable": true,
      "currentlySignaled": false,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::6",
          "line": 6
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-601",
      "sink": {
        "fqn": "PL::Packages/Env/Sources/Env/Router.swift::277",
        "line": 277
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/SafariRouter.swift::48",
          "line": 48
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/SafariRouter.swift::49",
          "line": 49
        },
        {
          "fqn": "PL::Packages/Env/Sources/Env/Router.swift::228",
          "line": 228
        },
        {
          "fqn": "PL::Packages/Env/Sources/Env/Router.swift::247",
          "line": 247
        },
        {
          "fqn": "PL::Packages/Env/Sources/Env/Router.swift::271",
          "line": 271
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/SafariRouter.swift::46",
          "line": 46
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-918",
      "sink": {
        "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::48",
        "line": 48
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::32",
          "line": 32
        },
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::41",
          "line": 41
        },
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::42",
          "line": 42
        },
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::44",
          "line": 44
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::30",
          "line": 30
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-22",
      "sink": {
        "fqn": "PL::Packages/Timeline/Sources/Timeline/actors/TimelineCache.swift::64",
        "line": 64
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::41",
          "line": 41
        },
        {
          "fqn": "PL::Packages/Timeline/Sources/Timeline/actors/TimelineCache.swift::59",
          "line": 59
        },
        {
          "fqn": "PL::Packages/Timeline/Sources/Timeline/actors/TimelineCache.swift::60",
          "line": 60
        },
        {
          "fqn": "PL::Packages/Timeline/Sources/Timeline/actors/TimelineCache.swift::61",
          "line": 61
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::39",
          "line": 39
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-502",
      "sink": {
        "fqn": "PL::Packages/DesignSystem/Sources/DesignSystem/Theme.swift::176",
        "line": 176
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::49",
          "line": 49
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::50",
          "line": 50
        },
        {
          "fqn": "PL::Packages/DesignSystem/Sources/DesignSystem/Theme.swift::173",
          "line": 173
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::48",
          "line": 48
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-1333",
      "sink": {
        "fqn": "PL::Packages/Models/Sources/Models/Alias/HTMLString.swift::421",
        "line": 421
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::58",
          "line": 58
        },
        {
          "fqn": "PL::Packages/Models/Sources/Models/Alias/HTMLString.swift::414",
          "line": 414
        },
        {
          "fqn": "PL::Packages/Models/Sources/Models/Alias/HTMLString.swift::415",
          "line": 415
        },
        {
          "fqn": "PL::Packages/Models/Sources/Models/Alias/HTMLString.swift::417",
          "line": 417
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::56",
          "line": 56
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-117",
      "sink": {
        "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::112",
        "line": 112
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::65",
          "line": 65
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::108",
          "line": 108
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::109",
          "line": 109
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::64",
          "line": 64
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-134",
      "sink": {
        "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::102",
        "line": 102
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::73",
          "line": 73
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::98",
          "line": 98
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::99",
          "line": 99
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticActionHandler.swift::71",
          "line": 71
        }
      ]
    },
    {
      "language": "swift",
      "rule": "CWE-321",
      "sink": {
        "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::16",
        "line": 16
      },
      "codeFlowLocations": [],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": []
    },
    {
      "language": "swift",
      "rule": "CWE-338",
      "sink": {
        "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::47",
        "line": 47
      },
      "codeFlowLocations": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::34",
          "line": 34
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::36",
          "line": 36
        },
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::44",
          "line": 44
        }
      ],
      "vulnerable": true,
      "currentlySignaled": true,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::IceCubesApp/App/Router/DiagnosticCrypto.swift::32",
          "line": 32
        }
      ]
    }
  ],
  "unsupported_cwes": [
    {
      "language": "swift",
      "rule": "CWE-259",
      "sink": {
        "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::6",
        "line": 6
      },
      "codeFlowLocations": [],
      "vulnerable": true,
      "currentlySignaled": false,
      "technologies": [],
      "comments": [],
      "reviewResults": [],
      "sourcesWhenGeneratedFromSarif": [
        {
          "fqn": "PL::Packages/NetworkClient/Sources/NetworkClient/InstanceSocialClient.swift::6",
          "line": 6
        }
      ]
    }
  ]
}