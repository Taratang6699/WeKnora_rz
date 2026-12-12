import Image from "next/image";
import { homeAssets } from "../../shared/header";

/** Show the complete original artwork; the viewport only trims blank canvas. */
export function BrandLogo({ priority = false }: { priority?: boolean }) {
  return <span className="wk-logo"><Image src={`${homeAssets}/brand/weknora-original.png`} alt="融智" width={1195} height={630} priority={priority} /></span>;
}
