# Accessibility verification

The application uses labeled inputs, text status, evidence buttons and a responsive layout. Print rules omit the toolbar and auxiliary interactions. Validate the interactive application with the keyboard and test report printing separately. The static Pages site has independent semantic navigation, visible focus and descriptive link text.

| Flow | Manual check |
| --- | --- |
| Search | Reach the labeled field with Tab and select a result without the pointer |
| Views | Navigate Overview, Failure analysis and Final report |
| Evidence drawer | Verify readable excerpt text, focus behavior and the close control |
| Charts and results | Confirm information remains available as text and at enlarged zoom |
| Status and errors | Check visible loading, unavailable and verification messages |
| Assistant | Use text whenever recording or speech is unavailable |
| Print | Inspect the PDF preview for clipping, hierarchy and citations |

Use desktop, tablet and mobile widths, zoom up to 200%, and check for horizontal overflow. Record tool findings separately from manual coverage. Test assistive technology and focus behavior before making conformance claims. [Frontend guide](docs/frontend.md)
