import ConvertPage from "../pages/ConvertPage";
import PDFToolsPage from "../pages/PDFToolsPage";

type Props = {
    page: string;
};

export default function Workspace({
    page
}: Props) {

    switch (page) {

        case "PDF Tools":
            return <PDFToolsPage />;

        default:
            return <ConvertPage />;

    }

}