5G Virtual Verification Framework (PHY Layer)

Overview



This project implements a virtual verification framework for 3GPP-style wireless PHY software, focused on OFDM-based transmission chains.

It is designed to emulate golden reference models, device-under-test (DUT) models, and automated verification flows, enabling early validation of wireless algorithms before hardware availability.



The framework follows industry verification practices used in modem, SoC, and virtual platform development.



Key Features



&nbsp;Golden Model vs DUT Architecture



&nbsp;OFDM PHY Chain (Tx/Rx)



&nbsp;Verification Metrics (EVM)



&nbsp;Automated Directed Tests



&nbsp;Verification-driven development methodology



&nbsp;Modular and extensible simulation environment



Architecture

5g-virtual-verification/

├── phy/              # PHY signal processing (OFDM)

├── verification/

│   ├── golden\_model.py   # Ideal reference implementation

│   ├── dut\_model.py      # DUT with controlled impairments

│   └── metrics.py        # EVM and verification metrics

├── tests/

│   ├── test\_ofdm\_chain.py

│   ├── test\_cfo.py

│   └── test\_awgn.py

├── virtual\_hw/       # Virtual hardware stubs

├── ai\_testing/       # AI-assisted verification (future work)

└── README.md



Verification Methodology

Golden Model



Bit-accurate, impairment-free reference



Represents the specification truth



Never modified during verification



DUT Model



Implements the same PHY chain



Includes realistic impairments such as:



Carrier Frequency Offset (CFO)



Numerical mismatches



Non-ideal processing effects



Metrics



EVM (Error Vector Magnitude) used to quantify PHY degradation



Enables pass/fail decisions aligned with PHY validation flows



Example Test Flow

py -3.10 -m tests.test\_ofdm\_chain





Example output:



EVM: 1.57

AssertionError: Golden and DUT should match (no impairments)





&nbsp;Test correctly fails when DUT deviates

&nbsp;Verification framework behaves as expected



Why This Project Matters



This project demonstrates practical experience in:



PHY-layer wireless signal processing



Verification frameworks and golden reference modeling



Virtual prototyping for wireless systems



Debugging multi-layer signal chain issues



Python-based test automation for communications systems



The structure and methodology mirror workflows used in modem development, silicon verification, and wireless system validation teams.



Future Extensions



&nbsp;Multipath channel models (EPA / EVA)



&nbsp;BER and SNR evaluation



&nbsp;AI-assisted anomaly detection in PHY chains



&nbsp;CI-based regression testing



&nbsp;Hardware emulation hooks



Technologies Used



Python 3.10



NumPy



Wireless PHY fundamentals (OFDM, EVM)



Verification-driven development principles



Author



Carlos Nava

M.Sc. Artificial Intelligence student @ UPM

Telecommunications Engineer

Focus: Wireless Systems · PHY Verification · AI-assisted Testing

