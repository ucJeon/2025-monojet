#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import argparse
import numpy as np
import ROOT

import matplotlib.pyplot as plt
import mplhep as hep

# ============================================================
# Style Settings
# ============================================================
frame_line_width = 5
hist_line_width  = 4
axis_label_size  = 30
axis_value_size  = 27
legend_text_size = 20

plt.style.use(hep.style.CMS)

ROOT.gROOT.SetBatch(True)
ROOT.gStyle.SetOptStat(0)

# ============================================================
# Plot configuration
# ============================================================
PLOT_PARAMS = {
    "a1":  ("u1PT",        60,  150, 1350, r"$p_T(j)$ [GeV]"),
    #"a2":  ("b1PT",        30,   20,  620, r"$p_T(b)$ [GeV]"),
    "a2":  ("b1PT",        20,   20,  420, r"$p_T(b)$ [GeV]"),
    "a3":  ("METPt",       60,  150, 1350, r"$p_T^{miss}$ [GeV]"),
    "a4":  ("u1Eta",       50,   -3,    3, r"$\eta(j)$"),
    "a5" : ("b1Eta" ,      50,   -3,    3, r"${\eta(b)}$"),
    #"a6" : ("METEta", 50, -3, 3, "${\eta}$(MET)"),
    #"a7" : ("u1Phi" , 100, -5, 5, "${\Phi}$(j)"),
    #"a8" : ("b1Phi" , 100, -5, 5, "${\Phi}$(b)"),
    #"a9" : ("METPhi", 100, -5, 5, "${\Phi}$(MET)"),
    #"a10" : ("u1Mass"  , 100 ,  0, 2000, "m(j)"),
    #"a11" : ("b1Mass"  , 100 ,  0, 2000, "m(b)"),
    #"a12" : ("METMass" , 100 ,  0, 2000, "m(MET)"),
    #"a13" : ("u1Mt"   , 100 ,  0, 2000, "m_{T}(j)"),
    #"a14" : ("b1Mt"   , 100 ,  0, 2000, "m_{T}(b)"),
    #"a15" : ("METMt"  , 100 ,  0, 2000, "m_{T}(MET)"),
    "b1" : ("ubDeltaR"   , 100, 0, 5, r"$\Delta R(j,b)$"),
    #"b2" : ("bMETDeltaR" , 100, 0, 5, "$\Delta R$(b,MET)"),
    #"b3" : ("METuDeltaR" , 100, 0, 5, "$\Delta R$(MET,j)"),
    "b4" : ("ubDeltaPhi"  , 40, -4, 4, r"$\Delta{\phi}(j,b)$"),
    "b5" : ("bMETDeltaPhi", 50, -5, 5, r"$\Delta\phi(b,p_T^{miss})$"),
    "b6" : ("METuDeltaPhi", 50, -5, 5, r"$\Delta\phi(p_T^{miss},j)$"),
    #"b7" : ("ubDeltaMt"   , 100,  0, 2000, "m_{T}(j,b)"),
    #"b8" : ("bMETDeltaMt" , 100,  0, 2000, "m_{T}(b,MET)")
    "b9":  ("METuDeltaMt",140,    0, 2800, r"$m_{\mathrm{T}}(j,p_{\mathrm{T}}^{\mathrm{miss}})$ [GeV]"),
    #"b10": ("METuMt",     120,    0, 2400, r"$m_T(j,p_T^{miss})$ [GeV]"),
}

CORR_PAIRS = [
    ("u1PT",  "b1PT",  (60, 150, 1350), (30,  20,  620),  r"$p_T(j)$ [GeV]",     r"$p_T(b)$ [GeV]",      "j_vs_b"),
    ("b1PT",  "METPt", (30,  20,  620), (60, 150, 1350),  r"$p_T(b)$ [GeV]",     r"$p_T^{miss}$ [GeV]",  "b_vs_met"),
    ("METPt", "u1PT",  (60, 150, 1350), (60, 150, 1350),  r"$p_T^{miss}$ [GeV]", r"$p_T(j)$ [GeV]",      "met_vs_j"),
]

BG_GROUPS = {
    "ttbar": {
        "label": r"$t\bar{t}$",
        "color": "#3f90da",
        "samples": [
            {"process": "ttbar", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7,8,9]},
        ],
    },
    "wjets": {
        "label": "W+jets",
        "color": "#ffa90e",
        "samples": [
            {"process": "wjets", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7,8]},
        ],
    },
    "zjets": {
        "label": "Z+jets",
        "color": "#bd1f01",
        "samples": [
            {"process": "zjets", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7,8]},
        ],
    },
    "vv": {
        "label": "VV",
        "color": "#94a4a2",
        "samples": [
            {"process": "zz4l",   "version": "v1.1.0", "indices": [0]},
            {"process": "ww2l2v", "version": "v1.1.0", "indices": [0]},
            {"process": "wz3l1v", "version": "v1.1.0", "indices": [0]},  # 이름 재확인 필요
            {"process": "wwlv2q", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7]},
            {"process": "wwlv2q", "version": "v1.2.0", "indices": [8,9]},
            {"process": "wz2l2q", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7]},
            {"process": "wz2l2q", "version": "v1.2.0", "indices": [8,9]},
            {"process": "wzlv2q", "version": "v1.1.0", "indices": [1,2,3,4,5,6,7]},
            {"process": "wzlv2q", "version": "v1.2.0", "indices": [8,9]},
        ],
    },
}

SIG_MASSES = ["1-0", "1-5", "2-0", "2-5"]
SIG_COLORS = ["#832db6", "#a96b59", "#e76300", "#1B9E77"]

LUMI_TEXT = {
    300:  r"300",
    # 300:  r"300 fb$^{-1}$ (13 TeV)",
    3000: r"3000",
    # 3000: r"3000 fb$^{-1}$ (13 TeV)",
}

# ============================================================
# Argument parser
# ============================================================
parser = argparse.ArgumentParser()
parser.add_argument("--mode", choices=["1d", "2d", "compare-bg"], default="1d")
parser.add_argument("--selection-version", "--sel", dest="sel", required=True,
                    help="e.g. v21")
parser.add_argument("--lumi", type=int, choices=[300, 3000], required=True)
parser.add_argument("--lam1", default="0-1")
parser.add_argument("--lam2", default="0-1")
parser.add_argument("--only", choices=["all", "ttbar", "wjets", "zjets", "vv"], default="all")
parser.add_argument("--compare-sel", default=None, help="for compare-bg mode")
parser.add_argument("--logy", action="store_true")
parser.add_argument("--logz", action="store_true")
parser.add_argument(
    "--non-normalize",
    type=float,
    default=None,
    metavar="SIG_SCALE",
    help="Draw non-normalized yields. Value = multiplicative factor for signal, e.g. --non-normalize 100"
)
args = parser.parse_args()

do_normalize = (args.non_normalize is None)
sig_scale = 1.0 if do_normalize else args.non_normalize

# ============================================================
# Path helpers
# ============================================================
BASE_DIR = "/users/ujeon/2025-monojet/MONOJET-WORKSPACE/src/postprocessing/root"

def data_dir(sel):
    return os.path.join(BASE_DIR, sel, "data")

def signal_path(mx1, lam1, lam2, sel):
    return os.path.join(
        data_dir(sel),
        f"sel_Signal_{mx1}_{lam1}_{lam2}.0_{sel}.root"
    )

def background_path(process, index, sel):
    return os.path.join(
        data_dir(sel),
        f"sel_{process}.{index}_{sel}.root"
    )

# ============================================================
# ROOT histogram readers
# ============================================================
def rdf_hist1d(path, branch, nbins, xmin, xmax):
    rdf = ROOT.RDataFrame("events", path)
    cols = [str(x) for x in rdf.GetColumnNames()]

    if branch not in cols:
        raise RuntimeError(f"[ERROR] Branch '{branch}' not found in {path}")

    required = ["XS", "Ngen"]
    for col in required:
        if col not in cols:
            raise RuntimeError(f"[ERROR] Required column '{col}' not found in {path}")

    lumi_pb = args.lumi * 1000.0
    rdf = rdf.Define("weight", f"XS * {lumi_pb} / Ngen")

    h = rdf.Histo1D((f"h_{branch}", "", nbins, xmin, xmax), branch, "weight").GetValue()

    arr = np.array([h.GetBinContent(i) for i in range(1, nbins + 1)], dtype=float)
    err = np.array([h.GetBinError(i)   for i in range(1, nbins + 1)], dtype=float)
    edges = np.array([h.GetBinLowEdge(i) for i in range(1, nbins + 2)], dtype=float)
    return arr, err, edges

def rdf_hist2d(path, xbranch, ybranch, bx, xmin, xmax, by, ymin, ymax):
    rdf = ROOT.RDataFrame("events", path)
    lumi_pb = args.lumi * 1000.0
    rdf = rdf.Define("weight", f"XS * {lumi_pb} / Ngen")
    h2 = rdf.Histo2D(
        (f"h2_{xbranch}_{ybranch}", "", bx, xmin, xmax, by, ymin, ymax),
        xbranch, ybranch, "weight"
    ).GetValue()

    z = np.zeros((by, bx), dtype=float)
    for ix in range(1, bx + 1):
        for iy in range(1, by + 1):
            z[iy - 1, ix - 1] = h2.GetBinContent(ix, iy)

    xedges = np.array([h2.GetXaxis().GetBinLowEdge(i) for i in range(1, bx + 2)], dtype=float)
    yedges = np.array([h2.GetYaxis().GetBinLowEdge(i) for i in range(1, by + 2)], dtype=float)
    return z, xedges, yedges

def get_bg_group_names(only):
    if only == "all":
        return ["ttbar", "wjets", "zjets", "vv"]
    return [only]

def get_bg_info(only):
    return [(name, BG_GROUPS[name]["label"], BG_GROUPS[name]["color"])
            for name in get_bg_group_names(only)]

def build_group_hist_2d(group_name, xbr, ybr, bx, xmin, xmax, by, ymin, ymax):
    group = BG_GROUPS[group_name]
    z_sum = None
    xedges = yedges = None
    for sample in group["samples"]:
        process = sample["process"]
        for idx in sample["indices"]:
            path = background_path(process, idx, args.sel)
            if not os.path.exists(path):
                print(f"[WARN] Missing file: {path}")
                continue
            z, xedges, yedges = rdf_hist2d(path, xbr, ybr, bx, xmin, xmax, by, ymin, ymax)
            z_sum = z if z_sum is None else z_sum + z
    if z_sum is None:
        raise FileNotFoundError(f"No valid files found for background group: {group_name}")
    return z_sum, xedges, yedges

def build_group_hist(group_name, branch, nbins, xmin, xmax):
    group = BG_GROUPS[group_name]

    total = None
    total_err2 = None
    edges_ref = None

    for sample in group["samples"]:
        process = sample["process"]
        for idx in sample["indices"]:
            path = background_path(process, idx, args.sel)

            if not os.path.exists(path):
                print(f"[WARN] Missing file: {path}")
                continue

            y, err, edges = rdf_hist1d(path, branch, nbins, xmin, xmax)

            if total is None:
                total = y.copy()
                total_err2 = err**2
                edges_ref = edges
            else:
                total += y
                total_err2 += err**2

    if total is None:
        raise FileNotFoundError(f"No valid files found for background group: {group_name}")

    return total, np.sqrt(total_err2), edges_ref

# ============================================================
# Plot helpers
# ============================================================
def normalize(arr, edges):
    widths = np.diff(edges)
    integral = np.sum(arr * widths)
    return arr / integral if integral > 0 else arr

def apply_axes_style(ax, xlabel=None, ylabel=None):
    for spine in ax.spines.values():
        spine.set_linewidth(frame_line_width / 2)
    ax.tick_params(axis="both", labelsize=axis_value_size, width=1.5, length=6)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=axis_label_size)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=axis_label_size)

def add_cms_label(ax, lumi):
    # hep.cms.label("Delphes", data=False, ax=ax, lumi=LUMI_TEXT[lumi])
    # hep.cms.label("Fast Simulation", ax=ax, lumi=LUMI_TEXT[lumi])
    hep.cms.label("", exp='', data=True, ax=ax, lumi=LUMI_TEXT[lumi])

# ============================================================
# 1D mode
# ============================================================
def plot_1d(plotname, branch, nbins, xmin, xmax, xlabel):
    outdir_mode = "1D_norm" if args.non_normalize is None else "1D_yield"
    outdir = f"./distributions/{args.sel}/lumi{args.lumi}/{outdir_mode}"
    os.makedirs(outdir, exist_ok=True)

    do_normalize = (args.non_normalize is None)
    sig_scale = 1.0 if do_normalize else float(args.non_normalize)

    bg_arrays = []
    bg_labels = []
    bg_colors = []

    for group_name in get_bg_group_names(args.only):
        y, _, edges = build_group_hist(group_name, branch, nbins, xmin, xmax)
        bg_arrays.append(y)
        bg_labels.append(BG_GROUPS[group_name]["label"])
        bg_colors.append(BG_GROUPS[group_name]["color"])

    if do_normalize:
        total_bg = np.sum(np.stack(bg_arrays), axis=0)
        integral = np.sum(total_bg * np.diff(edges))
        if integral > 0:
            bg_arrays = [y / integral for y in bg_arrays]

    sig_arrays = []
    sig_labels = []
    for mx1 in SIG_MASSES:
        path = signal_path(mx1, args.lam1, args.lam2, args.sel)
        y, _, edges = rdf_hist1d(path, branch, nbins, xmin, xmax)

        if do_normalize:
            y = normalize(y, edges)
            label = fr"$m_{{X_1}}={mx1.replace('-', '.')}~\mathrm{{TeV}}$"
        else:
            y = y * sig_scale
            label = fr"$m_{{X_1}}={mx1.replace('-', '.')}~\mathrm{{TeV}} \times {sig_scale:g}$"

        sig_arrays.append(y)
        sig_labels.append(label)

    fig, ax = plt.subplots(figsize=(11, 8.5))

    hep.histplot(
        bg_arrays,
        bins=edges,
        stack=True,
        histtype="fill",
        label=bg_labels,
        color=bg_colors,
        edgecolor="black",
        linewidth=1.0,
        ax=ax,
    )
    
    for y, label, color in zip(sig_arrays, sig_labels, SIG_COLORS):
        hep.histplot(
            y,
            bins=edges,
            histtype="step",
            linewidth=hist_line_width,
            color=color,
            label=label,
            ax=ax,
        )
    stacked_bg = np.sum(np.stack(bg_arrays), axis=0)
    ymax_bg = np.max(stacked_bg) if len(bg_arrays) > 0 else 0.0
    ymax_sig = max(np.max(y) for y in sig_arrays) if len(sig_arrays) > 0 else 0.0
    ymax = max(ymax_bg, ymax_sig)

    if branch in ("u1PT", "b1PT", "METPt", "METuDeltaMt"):
        ylabel = "Normalized events / 20 GeV" if do_normalize else "Events"
    else:
        ylabel = "Normalized events" if do_normalize else "Events"

    apply_axes_style(ax, xlabel=xlabel, ylabel=ylabel)
    add_cms_label(ax, args.lumi)
    if plotname in ["a4", "b5"]:
        current_legend_size = 15  # 특정 플롯에 대해서는 작게
    elif plotname in ["a5"]:
        current_legend_size = 13  # 특정 플롯에 대해서는 작게
    else:
        current_legend_size = legend_text_size # 기본값 (20)

    # 설정된 크기로 legend 생성
    ax.legend(fontsize=current_legend_size, frameon=False, ncol=2)
    # ax.legend(fontsize=legend_text_size, frameon=False, ncol=2)

    ax.set_xlim(xmin, xmax)
    ax.margins(x=0)

    if not args.logy:
        ax.set_ylim(0, 1.2 * ymax)

    if args.logy:
        ax.set_yscale("log")

    fig.tight_layout()
    png_path = os.path.join(outdir, f"{plotname}.png")
    pdf_path = os.path.join(outdir, f"{plotname}.pdf")
    eps_path = os.path.join(outdir, f"{plotname}.eps")

    fig.savefig(png_path, dpi=600, bbox_inches="tight")
    fig.savefig(pdf_path, bbox_inches="tight")
    fig.savefig(eps_path, bbox_inches="tight")

    plt.close(fig)
    print(f"[SAVED] {eps_path}")

# ============================================================
# 2D mode
# ============================================================
def plot_2d():
    outdir = f"./distributions/{args.sel}/lumi{args.lumi}/2D"
    os.makedirs(outdir, exist_ok=True)

    for xbr, ybr, (bx, xmin, xmax), (by, ymin, ymax), xl, yl, tag in CORR_PAIRS:
        # BG
        z_sum = None
        xedges = yedges = None
        for group_name in get_bg_group_names(args.only):
            z, xedges, yedges = build_group_hist_2d(group_name, xbr, ybr, bx, xmin, xmax, by, ymin, ymax)
            z_sum = z if z_sum is None else z_sum + z

        fig, ax = plt.subplots(figsize=(11, 9))
        mesh = ax.pcolormesh(xedges, yedges, z_sum, shading="auto")
        cb = fig.colorbar(mesh, ax=ax)
        cb.ax.tick_params(labelsize=axis_value_size)
        apply_axes_style(ax, xlabel=xl, ylabel=yl)
        add_cms_label(ax, args.lumi)
        if args.logz:
            mesh.set_norm("log")
        fig.tight_layout()
        outpath = os.path.join(outdir, f"{tag}_BG.png")
        fig.savefig(outpath, dpi=200)
        plt.close(fig)
        print(f"[SAVED] {outpath}")

        # SIG (대표: mx1 = 1-5)
        sig_path = signal_path("1-5", args.lam1, args.lam2, args.sel)
        z, xedges, yedges = rdf_hist2d(sig_path, xbr, ybr, bx, xmin, xmax, by, ymin, ymax)

        fig, ax = plt.subplots(figsize=(11, 9))
        mesh = ax.pcolormesh(xedges, yedges, z, shading="auto")
        cb = fig.colorbar(mesh, ax=ax)
        cb.ax.tick_params(labelsize=axis_value_size)
        apply_axes_style(ax, xlabel=xl, ylabel=yl)
        add_cms_label(ax, args.lumi)
        if args.logz:
            mesh.set_norm("log")
        fig.tight_layout()
        outpath = os.path.join(outdir, f"{tag}_SIG.png")
        fig.savefig(outpath, dpi=200)
        plt.close(fig)
        print(f"[SAVED] {outpath}")

# ============================================================
# BG comparison mode
# ============================================================
def build_total_bg(sel, branch, nbins, xmin, xmax):
    total = None
    total_err2 = None
    edges_ref = None

    for group_name in ["ttbar", "wjets", "zjets", "vv"]:
        y, err, edges = build_group_hist_for_sel(group_name, sel, branch, nbins, xmin, xmax)

        if total is None:
            total = y.copy()
            total_err2 = err**2
            edges_ref = edges
        else:
            total += y
            total_err2 += err**2

    return total, np.sqrt(total_err2), edges_ref

def build_group_hist_for_sel(group_name, sel, branch, nbins, xmin, xmax):
    group = BG_GROUPS[group_name]

    total = None
    total_err2 = None
    edges_ref = None

    for sample in group["samples"]:
        process = sample["process"]
        for idx in sample["indices"]:
            path = background_path(process, idx, sel)

            if not os.path.exists(path):
                print(f"[WARN] Missing file: {path}")
                continue

            y, err, edges = rdf_hist1d(path, branch, nbins, xmin, xmax)

            if total is None:
                total = y.copy()
                total_err2 = err**2
                edges_ref = edges
            else:
                total += y
                total_err2 += err**2

    if total is None:
        raise FileNotFoundError(f"No valid files found for {group_name} in {sel}")

    return total, np.sqrt(total_err2), edges_ref

def plot_bg_compare(plotname, branch, nbins, xmin, xmax, xlabel):
    if args.compare_sel is None:
        raise ValueError("--compare-sel is required for compare-bg mode")

    outdir = f"./distributions/compare_{args.sel}_vs_{args.compare_sel}/lumi{args.lumi}"
    os.makedirs(outdir, exist_ok=True)

    y1, e1, edges = build_total_bg(args.sel, branch, nbins, xmin, xmax)
    y2, e2, _     = build_total_bg(args.compare_sel, branch, nbins, xmin, xmax)

    centers = 0.5 * (edges[:-1] + edges[1:])
    widths  = np.diff(edges)

    ratio = np.divide(y2, y1, out=np.zeros_like(y1), where=y1 > 0)
    ratio_err = np.zeros_like(ratio)
    valid = (y1 > 0) & (y2 > 0)
    ratio_err[valid] = ratio[valid] * np.sqrt((e1[valid] / y1[valid])**2 + (e2[valid] / y2[valid])**2)

    fig, (ax, rax) = plt.subplots(
        2, 1, figsize=(12, 10),
        gridspec_kw={"height_ratios": [3, 1]},
        sharex=True
    )

    hep.histplot(y1, bins=edges, histtype="step", linewidth=hist_line_width,
                 color="blue", label=args.sel, ax=ax)
    hep.histplot(y2, bins=edges, histtype="step", linewidth=hist_line_width,
                 color="red", label=args.compare_sel, ax=ax)

    apply_axes_style(ax, ylabel="Events")
    add_cms_label(ax, args.lumi)
    ax.legend(fontsize=legend_text_size, frameon=False)
    ax.set_xlim(xmin, xmax)

    rax.errorbar(centers, ratio, xerr=widths/2, yerr=ratio_err,
                 fmt="o", color="black", markersize=4, linewidth=1.5)
    rax.axhline(1.0, color="gray", linestyle="--", linewidth=1.5)
    rax.set_ylim(0.0, 2.0)
    apply_axes_style(rax, xlabel=xlabel, ylabel=f"{args.compare_sel}/{args.sel}")

    fig.tight_layout()
    outpath = os.path.join(outdir, f"{plotname}.png")
    fig.savefig(outpath, dpi=200)
    plt.close(fig)
    print(f"[SAVED] {outpath}")

# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    if args.mode == "1d":
        for plotname, (branch, nbins, xmin, xmax, xlabel) in PLOT_PARAMS.items():
            plot_1d(plotname, branch, nbins, xmin, xmax, xlabel)

    elif args.mode == "2d":
        plot_2d()

    elif args.mode == "compare-bg":
        for plotname, (branch, nbins, xmin, xmax, xlabel) in PLOT_PARAMS.items():
            plot_bg_compare(plotname, branch, nbins, xmin, xmax, xlabel)
