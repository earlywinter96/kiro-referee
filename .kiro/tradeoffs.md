## Trade-offs Considered

Several real-world trade-offs are explicitly handled in this project:

1. Intelligence vs Availability  
   Live AI reasoning provides richer insights but may be limited by quota or model availability.
   A fallback referee ensures continuous decision support.

2. Model Capability vs API Stability  
   Newer models may offer better performance but are not always supported across API versions.
   Stable models are preferred to ensure consistent behavior.

3. Cost vs Ecosystem Maturity  
   Some APIs offer lower costs and advanced features, while others provide stronger tooling
   and enterprise stability at a higher cost.

By surfacing these trade-offs explicitly, the tool mirrors real engineering decision-making.
