%global tl_name luanumint
%global tl_revision 68918

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.2
Release:	%{tl_revision}.1
Summary:	Numerical integration using Lua inside LaTeX documents
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/luanumint
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luanumint.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luanumint.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package uses Lua to calculate the numerical integral value of real-
valued functions of a real variable over closed and bounded intervals.
The package provides commands to perform numerical integration using the
mid-point, trapezoidal, and Simpson's one-third and three-eighth rules.
The loadstring command is used to load and evaluate functions at
different points in the mathematics environment of Lua. The package also
provides commands to perform numerical integration using step-by-step
calculations. The package's commands have an optional argument to round
off the numbers to the desired number of decimal places. The breqn
package is loaded to display and align step-by-step calculations
properly. Advanced users can customize the code to achieve the desired
formatting of step-by-step computations. The package can assist in
creating various problems on numerical integration with their solutions.
The results obtained using different methods of numerical integration
can be compared. It can save users' efforts of doing computations
involving numerical integration in external software and copying them
inside LaTeX documents.

