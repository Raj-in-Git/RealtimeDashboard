# Example: top 10 rows from Parts table
TOP_PARTS = """
SELECT  TOP 100
    PartIdentifier,
    Identifier,
    CAST(Created AS VARCHAR(30)) AS Created,
    CAST(Modified AS VARCHAR(30)) AS Modified
FROM dbo.Parts
"""
