# NCE-2041 Northgate Clinic Expansion
# Exchange Information Requirements (EIR) - Doc NCE-PM-EIR-001 Rev 02, dated 2026-08-14
Information exchange: Stage 4 handover data drop (Exchange 3).

## Section 4 Naming
4.1 File and sheet names: <Project>-<Originator>-<Volume>-<Level>-<Type>-<Role>-<Number>, hyphen delimited.
4.2 Allowed codes. Project: NCE. Originator: ARC, MEP, STR. Volume: ZZ, V1. Level: 00, 01, 02, RF, ZZ.
    Type: DR (drawing), M3 (model). Role: A, M, S, E. Number: four digits.

## Section 5 Revisions
5.1 The revision in the drawing register shall equal the revision of the delivered file or model export.
5.2 Preliminary revisions use the format P## (for example P01).

## Section 6 Asset data (COBie Component sheet)
6.1 Required for every component: Name, TypeName, Space, TagNumber, SerialNumber, InstallationDate.
6.2 Additionally required for asset types Air Handling Unit, Pump and Fan: WarrantyStartDate.
6.3 Fields not listed in 6.1 or 6.2 are optional for Exchange 3.
