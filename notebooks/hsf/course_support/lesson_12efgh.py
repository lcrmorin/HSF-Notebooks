"""Data preparation and presentation for 12efgh_vulnerability_exposure_and_losses."""

import pandas as pd


def ecb_risk_score_table(hzrd_typ, *, RS_COLS, ecb_rs):
    T = ecb_rs[
        (ecb_rs["hzrd_typ"] == hzrd_typ)
        & (ecb_rs["stceg_instrmnt_typ"] == -1)
        & (ecb_rs["instttnl_sctr_crdtr_mrgd"] == -1)
    ].copy()
    T = T.dropna(subset=RS_COLS)
    T = T.sort_values(["crdtr_cntry", "stceg_ecnmc_actvty_name"])
    out = T[["crdtr_cntry", "stceg_ecnmc_actvty_name"] + RS_COLS].rename(
        columns={"crdtr_cntry": "Country", "stceg_ecnmc_actvty_name": "Activity"}
    )
    out[RS_COLS] = (100 * out[RS_COLS]).round(1)
    return out.reset_index(drop=True)


def ecb_loss_table(hzrd_typ, *, LOSS_COLS, ecb_loss):
    T = ecb_loss[ecb_loss["hzrd_typ"] == hzrd_typ].copy()
    T = T.dropna(subset=LOSS_COLS)
    T = T.sort_values(["crdtr_cntry", "stceg_ecnmc_actvty_name"])
    out = T[["crdtr_cntry", "stceg_ecnmc_actvty_name"] + LOSS_COLS].rename(
        columns={
            "crdtr_cntry": "Country",
            "stceg_ecnmc_actvty_name": "Activity",
            "physcl_rsk_near_mtrty_expctd_lss_prcntg_ptfl": "EL at maturity (%)",
            "physcl_rsk_near_annl_expctd_lss_prcntg_ptfl": "Annual EL (%)",
        }
    )
    out[["EL at maturity (%)", "Annual EL (%)"]] = (
        100 * out[["EL at maturity (%)", "Annual EL (%)"]]
    ).round(2)
    return out.reset_index(drop=True)


def load_snp_sheet(sheet, *, DATA_DIR):
    T = pd.read_excel(
        f"{DATA_DIR}/chap12_snp_physical_risk.xlsx", sheet_name=sheet, header=2
    )
    T.columns = [
        "Sector",
        "Weight_DM",
        "Weight_EM",
        "Exposure_DM",
        "Exposure_EM",
        "Sensitivity_DM",
        "Sensitivity_EM",
    ]
    return T
